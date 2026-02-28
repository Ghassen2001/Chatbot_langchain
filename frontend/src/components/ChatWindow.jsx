import React, { useRef, useEffect } from "react";
import ChatMessage from "./ChatMessage";
import "./ChatWindow.css";

export default function ChatWindow({ messages, loading }) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  return (
    <div className="chat-window">
      {messages.length === 0 && !loading && (
        <p className="empty-hint">Start a conversation below...</p>
      )}

      {messages.map((msg, i) => (
        <ChatMessage key={i} role={msg.role} content={msg.content} />
      ))}

      {loading && (
        <div className="chat-message assistant">
          <div className="avatar">🤖</div>
          <div className="bubble typing">Thinking…</div>
        </div>
      )}

      <div ref={bottomRef} />
    </div>
  );
}
