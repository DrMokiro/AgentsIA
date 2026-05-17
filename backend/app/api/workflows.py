from pathlib import Path

import yaml
from fastapi import APIRouter, HTTPException, Request

from app.core.config import settings

router = APIRouter()


@router.get("")
async def list_workflows():
    definitions_dir = settings.workflows_dir / "definitions"
    if not definitions_dir.exists():
        return {"workflows": []}

    workflows = []
    for path in definitions_dir.glob("*.yaml"):
        with path.open(encoding="utf-8") as f:
            data = yaml.safe_load(f)
        workflows.append({"id": data.get("id"), "name": data.get("name"), "file": path.name})
    return {"workflows": workflows}


@router.get("/{workflow_id}")
async def get_workflow(workflow_id: str):
    path = settings.workflows_dir / "definitions" / f"{workflow_id}.yaml"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Workflow introuvable")
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


@router.post("/{workflow_id}/run")
async def run_workflow(workflow_id: str, request: Request, payload: dict | None = None):
    """Point d'entrée pour exécuter un workflow (stub — brancher le moteur ici)."""
    path = settings.workflows_dir / "definitions" / f"{workflow_id}.yaml"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Workflow introuvable")

    return {
        "workflow_id": workflow_id,
        "status": "accepted",
        "message": "Exécution workflow — implémenter le moteur dans app/workflows/",
        "input": payload or {},
    }
