export interface AgentDefinition {
  id: string;
  name: string;
  description: string;
  prompt: string;
  model: string;
  tools: string[];
  workflow?: string;
  enabled: boolean;
}

export interface AgentRegistry {
  version: string;
  agents: AgentDefinition[];
}

export interface AgentRequest {
  agent_id: string;
  message: string;
  session_id?: string;
  context?: Record<string, unknown>;
  stream?: boolean;
}

export interface AgentResponse {
  agent_id: string;
  message: string;
  session_id?: string;
  metadata?: {
    model?: string;
    tokens_used?: number;
    workflow_id?: string;
  };
}
