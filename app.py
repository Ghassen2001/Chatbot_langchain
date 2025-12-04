import os
import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# -----------------------
# LLM FACTORY
# -----------------------

def get_llm():
    """
    Returns a ChatGoogleGenerativeAI LLM.
    Make sure GOOGLE_API_KEY is set in your environment.
    """
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0,
    )


# -----------------------
# ROLE-BASED CHATBOT CLASS
# (adapted from your notebook)
# -----------------------

class ChatbotWithRole:
    def __init__(self, llm, system_message: str = ""):
        # Prompt template with system message and conversation placeholder
        chat_conversation_template = ChatPromptTemplate.from_messages([
            ("system", system_message),
            ("placeholder", "{chat_conversation}"),
        ])

        self.chat_chain = chat_conversation_template | llm | StrOutputParser()
        self.chat_conversation = []  # list of (role, content) tuples

    def chat(self, prompt: str) -> str:
        # Add user message
        self.chat_conversation.append(("user", prompt))

        # Run the chain
        response = self.chat_chain.invoke(
            {"chat_conversation": self.chat_conversation}
        )

        # Add assistant response
        self.chat_conversation.append(("ai", response))

        return response

    def clear(self):
        self.chat_conversation = []


# -----------------------
# SYSTEM MESSAGES (PERSONAS)
# -----------------------

brief_chatbot_system_message = (
    "You always answer as briefly and concisely as possible."
)

curious_chatbot_system_message = (
    "You are incredibly curious, and often respond with reflections and questions "
    "that gently push the conversation toward deeper understanding of the topic."
)

increased_vocabulary_system_message = (
    "You always respond using challenging and often under-utilized vocabulary words, "
    "even when your response could be made more simply."
)

PERSONAS = {
    "Brief": brief_chatbot_system_message,
    "Curious": curious_chatbot_system_message,
    "Vocabulary-rich": increased_vocabulary_system_message,
}


# -----------------------
# STREAMLIT APP
# -----------------------

st.set_page_config(page_title="Role-based Chatbot", page_icon="💬", layout="centered")

st.title("Role-based Chatbot (LangChain + Google Gemini)")
st.write(
    "This app is a chatbot whose behavior changes according to a system message (role/persona)."
)

# Select persona
persona_name = st.selectbox(
    "Choose a chatbot persona:",
    options=list(PERSONAS.keys()),
    index=0,
)

st.caption(
    {
        "Brief": "Answers are short and to the point.",
        "Curious": "Asks questions back and explores ideas.",
        "Vocabulary-rich": "Uses advanced and uncommon vocabulary.",
    }[persona_name]
)

# Initialize session state containers
if "chatbots" not in st.session_state:
    st.session_state.chatbots = {}

if "messages" not in st.session_state:
    # store messages per persona: {persona_name: [{"role": "user"/"assistant", "content": "..."}]}
    st.session_state.messages = {}

# Build or reuse chatbot for current persona
if persona_name not in st.session_state.chatbots:
    llm = get_llm()
    system_message = PERSONAS[persona_name]
    st.session_state.chatbots[persona_name] = ChatbotWithRole(llm, system_message)

chatbot: ChatbotWithRole = st.session_state.chatbots[persona_name]

# Buttons row
col1, col2 = st.columns(2)
with col1:
    if st.button("Clear conversation"):
        chatbot.clear()
        st.session_state.messages[persona_name] = []

with col2:
    st.write("")  # spacer

# Show conversation history for this persona
messages_for_persona = st.session_state.messages.get(persona_name, [])

for msg in messages_for_persona:
    role = msg["role"]
    content = msg["content"]
    with st.chat_message(role):
        st.markdown(content)

# Chat input
user_prompt = st.chat_input("Type your message here...")

if user_prompt:
    # Display user message
    messages_for_persona.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Get response from chatbot
    response = chatbot.chat(user_prompt)

    # Display assistant response
    messages_for_persona.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

    # Save back into session_state
    st.session_state.messages[persona_name] = messages_for_persona
