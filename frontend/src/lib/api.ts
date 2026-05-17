const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export interface AgentSummary {
  id: string;
  name: string;
  description: string;
  enabled: boolean;
}

export async function fetchAgents(): Promise<AgentSummary[]> {
  const res = await fetch(`${API_URL}/api/v1/agents`, { cache: "no-store" });
  if (!res.ok) throw new Error("Impossible de charger les agents");
  const data = await res.json();
  return data.agents;
}

export async function chatWithAgent(
  agentId: string,
  message: string,
): Promise<{ message: string }> {
  const res = await fetch(`${API_URL}/api/v1/agents/${agentId}/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail ?? "Erreur lors du chat");
  }
  return res.json();
}
