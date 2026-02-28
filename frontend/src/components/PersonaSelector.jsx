import React from "react";
import "./PersonaSelector.css";

export default function PersonaSelector({ personas, selected, onSelect }) {
  return (
    <div className="persona-selector">
      <label htmlFor="persona-select">Choose a chatbot persona:</label>
      <select
        id="persona-select"
        value={selected}
        onChange={(e) => onSelect(e.target.value)}
      >
        {personas.map((p) => (
          <option key={p.name} value={p.name}>
            {p.name}
          </option>
        ))}
      </select>
      <p className="persona-desc">
        {personas.find((p) => p.name === selected)?.description}
      </p>
    </div>
  );
}
