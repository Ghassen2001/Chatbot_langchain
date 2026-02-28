const API_BASE = process.env.REACT_APP_API_URL || "http://localhost:5000";

/**
 * Fetch the list of available personas from the backend.
 * @returns {Promise<Array<{name: string, description: string}>>}
 */
export async function fetchPersonas() {
  const res = await fetch(`${API_BASE}/api/personas`);
  if (!res.ok) throw new Error("Failed to fetch personas");
  return res.json();
}

/**
 * Create a new chat session and return its id.
 * @returns {Promise<string>} session_id
 */
export async function createSession() {
  const res = await fetch(`${API_BASE}/api/session`, { method: "POST" });
  if (!res.ok) throw new Error("Failed to create session");
  const data = await res.json();
  return data.session_id;
}

/**
 * Send a chat message.
 * @param {string} sessionId
 * @param {string} persona
 * @param {string} message
 * @returns {Promise<{response: string, messages: Array}>}
 */
export async function sendMessage(sessionId, persona, message) {
  const res = await fetch(`${API_BASE}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      session_id: sessionId,
      persona,
      message,
    }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.error || "Chat request failed");
  }
  return res.json();
}

/**
 * Fetch conversation messages for a session + persona.
 */
export async function fetchMessages(sessionId, persona) {
  const res = await fetch(
    `${API_BASE}/api/messages?session_id=${encodeURIComponent(sessionId)}&persona=${encodeURIComponent(persona)}`
  );
  if (!res.ok) throw new Error("Failed to fetch messages");
  const data = await res.json();
  return data.messages;
}

/**
 * Clear conversation for a session + persona.
 */
export async function clearConversation(sessionId, persona) {
  const res = await fetch(`${API_BASE}/api/clear`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId, persona }),
  });
  if (!res.ok) throw new Error("Failed to clear conversation");
  return res.json();
}
