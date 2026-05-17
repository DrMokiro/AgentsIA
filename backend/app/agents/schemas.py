from pydantic import BaseModel, Field


class AgentDefinition(BaseModel):
    id: str
    name: str
    description: str
    prompt: str
    model: str
    tools: list[str] = Field(default_factory=list)
    workflow: str | None = None
    enabled: bool = True


class AgentChatRequest(BaseModel):
    message: str
    session_id: str | None = None
    context: dict | None = None
    stream: bool = False


class AgentChatResponse(BaseModel):
    agent_id: str
    message: str
    session_id: str | None = None
    metadata: dict | None = None
