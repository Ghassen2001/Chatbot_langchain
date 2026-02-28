import React, { useState, useEffect, useCallback } from "react";
import HomePage from "./components/HomePage";
import PersonaSelector from "./components/PersonaSelector";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";
import {
  fetchPersonas,
  createSession,
  sendMessage,
  fetchMessages,
  clearConversation,
} from "./api";
import "./App.css";

export default function App() {
  const [page, setPage] = useState("home"); // "home" | "chat"
  const [personas, setPersonas] = useState([]);
  const [selectedPersona, setSelectedPersona] = useState("");
  const [sessionId, setSessionId] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // ---- Bootstrap: fetch personas & create session ----
  useEffect(() => {
    async function init() {
      try {
        const [ps, sid] = await Promise.all([
          fetchPersonas(),
          createSession(),
        ]);
        setPersonas(ps);
        setSelectedPersona(ps[0]?.name || "Brief");
        setSessionId(sid);
      } catch (err) {
        setError("Could not connect to the backend. Is it running on port 5000?");
      }
    }
    init();
  }, []);

  // ---- When persona changes, load its messages ----
  const loadMessages = useCallback(async () => {
    if (!sessionId || !selectedPersona) return;
    try {
      const msgs = await fetchMessages(sessionId, selectedPersona);
      setMessages(msgs);
    } catch {
      /* first load may return [] – that's fine */
    }
  }, [sessionId, selectedPersona]);

  useEffect(() => {
    loadMessages();
  }, [loadMessages]);

  // ---- Send a message ----
  const handleSend = async (text) => {
    // Optimistically show user message
    setMessages((prev) => [...prev, { role: "user", content: text }]);
    setLoading(true);
    setError("");

    try {
      const data = await sendMessage(sessionId, selectedPersona, text);
      setMessages(data.messages);
    } catch (err) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  // ---- Clear conversation ----
  const handleClear = async () => {
    try {
      await clearConversation(sessionId, selectedPersona);
      setMessages([]);
    } catch {
      setError("Failed to clear conversation");
    }
  };

  // ---- Navigate to chat ----
  const handleStart = () => setPage("chat");

  // ---- Home page ----
  if (page === "home") {
    return <HomePage onStart={handleStart} />;
  }

  // ---- Chat page ----
  return (
    <div className="app-container">
      <header className="app-header">
        <button className="btn-back" onClick={() => setPage("home")}>
          ← Home
        </button>
        <h1>💬 Role-based Chatbot</h1>
        <p className="subtitle">LangChain + Google Gemini</p>
      </header>

      {error && <div className="error-banner">{error}</div>}

      <PersonaSelector
        personas={personas}
        selected={selectedPersona}
        onSelect={setSelectedPersona}
      />

      <div className="toolbar">
        <button className="btn-clear" onClick={handleClear}>
          Clear conversation
        </button>
      </div>

      <ChatWindow messages={messages} loading={loading} />
      <ChatInput onSend={handleSend} disabled={loading || !sessionId} />
    </div>
  );
}
