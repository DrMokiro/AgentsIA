# Backend AgentsIA

API FastAPI modulaire pour l'exécution d'agents IA.

## Démarrage rapide

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -e ".[dev]"
cp ..\.env.example ..\.env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Documentation interactive : http://localhost:8000/docs

## Structure

```
app/
├── api/          # Routes HTTP
├── core/         # Config, sécurité
├── services/     # LLM, Supabase, n8n
├── agents/       # Runtime agents
└── workflows/    # Moteur workflows YAML
```
