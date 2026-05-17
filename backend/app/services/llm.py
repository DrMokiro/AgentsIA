from app.core.config import settings


class LLMService:
    """Service LLM — brancher OpenAI / Anthropic ici."""

    async def complete(self, system: str, user: str, model: str) -> str:
        if settings.openai_api_key:
            return await self._complete_openai(system, user, model)
        return self._stub_response(system, user, model)

    async def _complete_openai(self, system: str, user: str, model: str) -> str:
        import httpx

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {settings.openai_api_key}"},
                json={
                    "model": model,
                    "messages": [
                        {"role": "system", "content": system},
                        {"role": "user", "content": user},
                    ],
                },
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]

    def _stub_response(self, system: str, user: str, model: str) -> str:
        return (
            f"[Mode démo — configurez OPENAI_API_KEY]\n\n"
            f"**Modèle** : {model}\n"
            f"**Votre message** : {user}\n\n"
            f"_Prompt système chargé ({len(system)} caractères)._"
        )
