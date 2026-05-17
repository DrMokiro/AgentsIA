import { AgentChat } from "@/components/AgentChat";

export default function HomePage() {
  return (
    <main
      style={{
        maxWidth: 720,
        margin: "0 auto",
        padding: "3rem 1.5rem",
      }}
    >
      <header style={{ marginBottom: "2rem" }}>
        <h1 style={{ fontSize: "1.75rem", fontWeight: 600 }}>AgentsIA</h1>
        <p style={{ color: "var(--muted)", marginTop: "0.5rem" }}>
          Plateforme modulaire d&apos;agents IA — backend, Supabase, n8n
        </p>
      </header>
      <AgentChat />
    </main>
  );
}
