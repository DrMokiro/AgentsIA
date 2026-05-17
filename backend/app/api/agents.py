from fastapi import APIRouter, HTTPException, Request

from app.agents.runner import AgentRunner
from app.agents.schemas import AgentChatRequest, AgentChatResponse

router = APIRouter()


@router.get("")
async def list_agents(request: Request):
    registry = request.app.state.agent_registry
    return {"agents": [a.model_dump() for a in registry.list_enabled()]}


@router.get("/{agent_id}")
async def get_agent(agent_id: str, request: Request):
    agent = request.app.state.agent_registry.get(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent introuvable")
    return agent.model_dump()


@router.post("/{agent_id}/chat", response_model=AgentChatResponse)
async def chat(agent_id: str, body: AgentChatRequest, request: Request):
    registry = request.app.state.agent_registry
    agent = registry.get(agent_id)
    if not agent or not agent.enabled:
        raise HTTPException(status_code=404, detail="Agent introuvable ou désactivé")

    runner = AgentRunner(registry)
    try:
        result = await runner.run(agent_id, body)
    except FileNotFoundError as e:
        raise HTTPException(status_code=500, detail=str(e)) from e

    return result
