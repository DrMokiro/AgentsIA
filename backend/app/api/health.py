from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/health")
async def health_check(request: Request):
    registry = getattr(request.app.state, "agent_registry", None)
    agents_count = len(registry.list_enabled()) if registry else 0
    return {
        "status": "ok",
        "service": "agentsia-backend",
        "agents_loaded": agents_count,
    }
