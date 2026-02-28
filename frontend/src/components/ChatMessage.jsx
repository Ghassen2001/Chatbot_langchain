import React from "react";
import ReactMarkdown from "react-markdown";
import "./ChatMessage.css";

export default function ChatMessage({ role, content }) {
  const isUser = role === "user";

  return (
    <div className={`chat-message ${isUser ? "user" : "assistant"}`}>
      <div className="avatar">{isUser ? "🧑" : "🤖"}</div>
      <div className="bubble">
        <ReactMarkdown>{content}</ReactMarkdown>
      </div>
    </div>
  );
}
