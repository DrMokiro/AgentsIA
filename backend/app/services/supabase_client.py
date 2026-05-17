from app.core.config import settings


class SupabaseService:
    def __init__(self):
        self._client = None
        if settings.supabase_url and settings.supabase_service_role_key:
            from supabase import create_client

            self._client = create_client(
                settings.supabase_url,
                settings.supabase_service_role_key,
            )

    @property
    def is_configured(self) -> bool:
        return self._client is not None

    async def save_message(
        self,
        session_id: str,
        role: str,
        content: str,
        agent_id: str | None = None,
    ) -> None:
        if not self._client:
            return
        self._client.table("messages").insert(
            {
                "conversation_id": session_id,
                "role": role,
                "content": content,
                "agent_id": agent_id,
            }
        ).execute()
