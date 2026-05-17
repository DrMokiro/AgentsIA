"use client";

import { useEffect, useState } from "react";
import { chatWithAgent, fetchAgents, type AgentSummary } from "@/lib/api";

export function AgentChat() {
  const [agents, setAgents] = useState<AgentSummary[]>([]);
  const [agentId, setAgentId] = useState("assistant");
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchAgents()
      .then(setAgents)
      .catch(() => setError("Backend indisponible — démarrez l'API sur le port 8000"));
  }, []);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!message.trim()) return;
    setLoading(true);
    setError(null);
    setReply(null);
    try {
      const data = await chatWithAgent(agentId, message);
      setReply(data.message);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erreur inconnue");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section
      style={{
        background: "var(--surface)",
        border: "1px solid var(--border)",
        borderRadius: 12,
        padding: "1.5rem",
      }}
    >
      <form onSubmit={handleSubmit}>
        <label style={{ display: "block", marginBottom: "0.5rem", fontSize: "0.875rem" }}>
          Agent
        </label>
        <select
          value={agentId}
          onChange={(e) => setAgentId(e.target.value)}
          style={{
            width: "100%",
            padding: "0.5rem",
            marginBottom: "1rem",
            background: "var(--bg)",
            color: "var(--text)",
            border: "1px solid var(--border)",
            borderRadius: 8,
          }}
        >
          {agents.length === 0 && <option value="assistant">assistant</option>}
          {agents.map((a) => (
            <option key={a.id} value={a.id}>
              {a.name}
            </option>
          ))}
        </select>

        <label style={{ display: "block", marginBottom: "0.5rem", fontSize: "0.875rem" }}>
          Message
        </label>
        <textarea
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          rows={4}
          placeholder="Posez votre question…"
          style={{
            width: "100%",
            padding: "0.75rem",
            marginBottom: "1rem",
            background: "var(--bg)",
            color: "var(--text)",
            border: "1px solid var(--border)",
            borderRadius: 8,
            resize: "vertical",
          }}
        />

        <button
          type="submit"
          disabled={loading}
          style={{
            padding: "0.625rem 1.25rem",
            background: "var(--accent)",
            color: "#fff",
            border: "none",
            borderRadius: 8,
            cursor: loading ? "wait" : "pointer",
            fontWeight: 500,
          }}
        >
          {loading ? "Envoi…" : "Envoyer"}
        </button>
      </form>

      {error && (
        <p style={{ color: "#f87171", marginTop: "1rem", fontSize: "0.875rem" }}>{error}</p>
      )}

      {reply && (
        <article
          style={{
            marginTop: "1.5rem",
            paddingTop: "1.5rem",
            borderTop: "1px solid var(--border)",
            whiteSpace: "pre-wrap",
            fontSize: "0.9375rem",
          }}
        >
          {reply}
        </article>
      )}
    </section>
  );
}
