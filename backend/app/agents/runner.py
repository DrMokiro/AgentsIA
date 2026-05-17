from app.agents.schemas import AgentChatRequest, AgentChatResponse
from app.core.config import settings
from app.services.agent_registry import AgentRegistry
from app.services.llm import LLMService
from app.services.prompt_loader import PromptLoader
from app.services.supabase_client import SupabaseService


class AgentRunner:
    def __init__(self, registry: AgentRegistry):
        self.registry = registry
        self.prompts = PromptLoader(settings.prompts_dir)
        self.llm = LLMService()
        self.db = SupabaseService()

    async def run(self, agent_id: str, request: AgentChatRequest) -> AgentChatResponse:
        agent = self.registry.get(agent_id)
        if not agent:
            raise ValueError(f"Agent {agent_id} introuvable")

        system_prompt = self.prompts.load(agent.prompt)
        user_message = request.message

        reply = await self.llm.complete(
            system=system_prompt,
            user=user_message,
            model=agent.model.replace("${DEFAULT_LLM_MODEL}", settings.default_llm_model),
        )

        if request.session_id and self.db.is_configured:
            await self.db.save_message(
                session_id=request.session_id,
                role="user",
                content=request.message,
            )
            await self.db.save_message(
                session_id=request.session_id,
                role="assistant",
                content=reply,
                agent_id=agent_id,
            )

        return AgentChatResponse(
            agent_id=agent_id,
            message=reply,
            session_id=request.session_id,
            metadata={"model": agent.model},
        )
