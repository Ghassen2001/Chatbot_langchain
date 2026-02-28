import React from "react";
import "./HomePage.css";

export default function HomePage({ onStart }) {
  return (
    <div className="home-page">
      <div className="hero">
        <span className="hero-icon">💬</span>
        <h1>Role-based Chatbot</h1>
        <p className="hero-subtitle">
          Powered by <strong>LangChain</strong> &amp; <strong>Google Gemini</strong>
        </p>
      </div>

      <section className="intro">
        <p>
          This is an AI-powered chatbot whose behavior changes depending on the
          <strong> persona</strong> you choose. Each persona uses a different
          system prompt to shape how the model responds.
        </p>
      </section>

      <section className="personas-overview">
        <h2>Available Personas</h2>
        <div className="persona-cards">
          <div className="persona-card">
            <span className="card-icon">⚡</span>
            <h3>Brief</h3>
            <p>
              Answers are short and to the point. Perfect when you need quick,
              concise responses without extra fluff.
            </p>
          </div>

          <div className="persona-card">
            <span className="card-icon">🔍</span>
            <h3>Curious</h3>
            <p>
              Asks reflective questions and explores ideas with you, pushing the
              conversation toward deeper understanding.
            </p>
          </div>

          <div className="persona-card">
            <span className="card-icon">📚</span>
            <h3>Vocabulary-rich</h3>
            <p>
              Uses advanced and uncommon vocabulary in every response — great for
              expanding your word repertoire.
            </p>
          </div>
        </div>
      </section>

      <section className="how-it-works">
        <h2>How It Works</h2>
        <ol>
          <li>
            <strong>Pick a persona</strong> — choose the conversation style you prefer.
          </li>
          <li>
            <strong>Start chatting</strong> — type a message and the AI responds in character.
          </li>
          <li>
            <strong>Switch anytime</strong> — each persona keeps its own conversation history.
          </li>
          <li>
            <strong>Clear &amp; restart</strong> — reset a conversation whenever you like.
          </li>
        </ol>
      </section>

      <section className="tech-stack">
        <h2>Tech Stack</h2>
        <div className="tech-badges">
          <span className="badge">React</span>
          <span className="badge">Flask</span>
          <span className="badge">LangChain</span>
          <span className="badge">Google Gemini</span>
        </div>
      </section>

      <button className="btn-start" onClick={onStart}>
        🚀 Start Chatting
      </button>
    </div>
  );
}
