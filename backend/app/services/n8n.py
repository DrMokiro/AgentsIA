from pathlib import Path

import yaml

from app.core.config import settings


class N8nClient:
    async def trigger_webhook(self, workflow_key: str, payload: dict) -> dict:
        mapping = self._load_mapping(workflow_key)
        if not mapping:
            return {"error": f"Aucun mapping n8n pour '{workflow_key}'"}

        base = settings.n8n_webhook_base_url.rstrip("/")
        path = mapping["webhook_path"].lstrip("/")
        url = f"{base}/{path}"

        import httpx

        headers = {}
        if settings.n8n_webhook_secret:
            headers["X-N8N-Webhook-Secret"] = settings.n8n_webhook_secret

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url, json=payload, headers=headers)
            return {
                "status_code": response.status_code,
                "body": response.text,
                "workflow": mapping.get("n8n_workflow_name"),
            }

    def _load_mapping(self, workflow_key: str) -> dict | None:
        path = settings.workflows_dir / "mappings" / "n8n-webhooks.yaml"
        if not path.exists():
            return None
        with path.open(encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return data.get("mappings", {}).get(workflow_key)
