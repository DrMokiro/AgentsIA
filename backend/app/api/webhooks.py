from fastapi import APIRouter, Header, HTTPException, Request

from app.core.config import settings
from app.services.n8n import N8nClient

router = APIRouter()


@router.post("/n8n/callback")
async def n8n_callback(request: Request, x_n8n_webhook_secret: str | None = Header(None)):
    if settings.n8n_webhook_secret and x_n8n_webhook_secret != settings.n8n_webhook_secret:
        raise HTTPException(status_code=401, detail="Secret webhook invalide")

    payload = await request.json()
    return {"received": True, "payload_keys": list(payload.keys())}


@router.post("/n8n/trigger/{workflow_key}")
async def trigger_n8n_workflow(workflow_key: str, body: dict):
    client = N8nClient()
    result = await client.trigger_webhook(workflow_key, body)
    return result
