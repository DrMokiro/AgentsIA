from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import agents, health, webhooks, workflows
from app.core.config import settings
from app.services.agent_registry import AgentRegistry


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.agent_registry = AgentRegistry.load()
    yield
    app.state.agent_registry = None


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Plateforme modulaire d'agents IA",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, tags=["Health"])
app.include_router(agents.router, prefix="/api/v1/agents", tags=["Agents"])
app.include_router(workflows.router, prefix="/api/v1/workflows", tags=["Workflows"])
app.include_router(webhooks.router, prefix="/api/v1/webhooks", tags=["Webhooks"])
