"""
Flask backend for the Role-based Chatbot.
Exposes REST API endpoints consumed by the React frontend.
"""

import os
import uuid
from flask import Flask, request, jsonify
from flask_cors import CORS

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# -------------------------------------------------------
# App setup
# -------------------------------------------------------

app = Flask(__name__)
CORS(app)  # allow React dev server (localhost:3000) to call the API


# -------------------------------------------------------
# LLM factory
# -------------------------------------------------------

def get_llm():
    """Return a ChatGoogleGenerativeAI instance.
    Requires GOOGLE_API_KEY in the environment.
    """
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
    )


# -------------------------------------------------------
# ChatbotWithRole (same logic as original)
# -------------------------------------------------------

class ChatbotWithRole:
    def __init__(self, llm, system_message: str = ""):
        chat_conversation_template = ChatPromptTemplate.from_messages([
            ("system", system_message),
            ("placeholder", "{chat_conversation}"),
        ])
        self.chat_chain = chat_conversation_template | llm | StrOutputParser()
        self.chat_conversation: list[tuple[str, str]] = []

    def chat(self, prompt: str) -> str:
        self.chat_conversation.append(("user", prompt))
        response = self.chat_chain.invoke(
            {"chat_conversation": self.chat_conversation}
        )
        self.chat_conversation.append(("ai", response))
        return response

    def clear(self):
        self.chat_conversation = []


# -------------------------------------------------------
# Personas
# -------------------------------------------------------

PERSONAS = {
    "Brief": "You always answer as briefly and concisely as possible.",
    "Curious": (
        "You are incredibly curious, and often respond with reflections and questions "
        "that gently push the conversation toward deeper understanding of the topic."
    ),
    "Vocabulary-rich": (
        "You always respond using challenging and often under-utilized vocabulary words, "
        "even when your response could be made more simply."
    ),
}

PERSONA_DESCRIPTIONS = {
    "Brief": "Answers are short and to the point.",
    "Curious": "Asks questions back and explores ideas.",
    "Vocabulary-rich": "Uses advanced and uncommon vocabulary.",
}


# -------------------------------------------------------
# In-memory session store  (session_id -> {persona -> ChatbotWithRole})
# Also keep a display-friendly message list per session/persona.
# -------------------------------------------------------

sessions: dict[str, dict] = {}


def _get_or_create_session(session_id: str) -> dict:
    if session_id not in sessions:
        sessions[session_id] = {"chatbots": {}, "messages": {}}
    return sessions[session_id]


def _get_chatbot(session: dict, persona: str) -> ChatbotWithRole:
    if persona not in session["chatbots"]:
        llm = get_llm()
        session["chatbots"][persona] = ChatbotWithRole(llm, PERSONAS[persona])
        session["messages"][persona] = []
    return session["chatbots"][persona]


# -------------------------------------------------------
# API routes
# -------------------------------------------------------

@app.route("/")
def health_check():
    """Root health-check endpoint."""
    return jsonify({"status": "ok", "message": "Chatbot API is running"})


@app.route("/api/personas", methods=["GET"])
def list_personas():
    """Return the available personas with descriptions."""
    data = [
        {"name": name, "description": PERSONA_DESCRIPTIONS[name]}
        for name in PERSONAS
    ]
    return jsonify(data)


@app.route("/api/session", methods=["POST"])
def create_session():
    """Create a new chat session and return its id."""
    session_id = str(uuid.uuid4())
    _get_or_create_session(session_id)
    return jsonify({"session_id": session_id})


@app.route("/api/chat", methods=["POST"])
def chat():
    """Send a user message and get the assistant reply.

    JSON body:
        session_id: str
        persona:    str   (one of the persona names)
        message:    str
    """
    body = request.get_json(force=True)
    session_id = body.get("session_id", "")
    persona = body.get("persona", "Brief")
    message = body.get("message", "").strip()

    if not session_id:
        return jsonify({"error": "session_id is required"}), 400
    if not message:
        return jsonify({"error": "message is required"}), 400
    if persona not in PERSONAS:
        return jsonify({"error": f"Unknown persona: {persona}"}), 400

    session = _get_or_create_session(session_id)
    chatbot = _get_chatbot(session, persona)

    response_text = chatbot.chat(message)

    # Save display messages
    session["messages"][persona].append({"role": "user", "content": message})
    session["messages"][persona].append({"role": "assistant", "content": response_text})

    return jsonify({
        "response": response_text,
        "messages": session["messages"][persona],
    })


@app.route("/api/messages", methods=["GET"])
def get_messages():
    """Return the conversation history for a session + persona.

    Query params: session_id, persona
    """
    session_id = request.args.get("session_id", "")
    persona = request.args.get("persona", "Brief")

    if not session_id or session_id not in sessions:
        return jsonify({"messages": []})

    session = sessions[session_id]
    msgs = session["messages"].get(persona, [])
    return jsonify({"messages": msgs})


@app.route("/api/clear", methods=["POST"])
def clear_conversation():
    """Clear conversation history for a session + persona.

    JSON body: session_id, persona
    """
    body = request.get_json(force=True)
    session_id = body.get("session_id", "")
    persona = body.get("persona", "Brief")

    if session_id in sessions:
        session = sessions[session_id]
        if persona in session["chatbots"]:
            session["chatbots"][persona].clear()
        session["messages"][persona] = []

    return jsonify({"status": "ok"})


# -------------------------------------------------------
# Run
# -------------------------------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
