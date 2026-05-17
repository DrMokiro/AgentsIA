# AgentsIA

Plateforme modulaire d'agents IA — architecture professionnelle avec backend FastAPI, frontend Next.js, Supabase et automatisation n8n.

## Fonctionnalités

- **Agents modulaires** — registre YAML, prompts versionnés, schémas JSON
- **API REST** — exécution d'agents, liste des workflows, webhooks n8n
- **Persistance** — Supabase (auth, conversations, messages, logs)
- **Automatisation** — intégration n8n via webhooks mappés
- **Frontend** — interface de chat minimaliste prête à étendre

## Structure du projet

```
AgentsIA/
├── agents/           # Registre et définitions des agents
├── prompts/          # Instructions système et templates
├── workflows/        # Pipelines YAML + mappings n8n
├── backend/          # API FastAPI (Python 3.11+)
├── frontend/         # Application Next.js 15
├── supabase/         # Migrations et config Supabase CLI
├── n8n/              # Exports workflows d'automatisation
├── shared/           # Types partagés TypeScript
├── docs/             # Documentation architecture
└── .github/          # CI/CD et templates GitHub
```

## Prérequis

| Outil | Version |
|-------|---------|
| Python | ≥ 3.11 |
| Node.js | ≥ 20 |
| Docker | optionnel (n8n) |
| Supabase CLI | recommandé |

## Démarrage rapide

### 1. Configuration

```bash
cp .env.example .env
# Éditer .env avec vos clés (OpenAI, Supabase, etc.)
```

### 2. Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
```

API : http://localhost:8000/docs

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

UI : http://localhost:3000

### 4. Supabase (local)

```bash
supabase start
supabase db push
```

### 5. n8n (Docker)

```bash
docker compose up n8n -d
```

Interface : http://localhost:5678

## Ajouter un agent

1. Créer `prompts/system/mon-agent.md`
2. Ajouter une entrée dans `agents/registry.yaml`
3. Redémarrer le backend — l'agent apparaît dans l'API et le frontend

## Documentation

- [Architecture détaillée](docs/architecture.md)
- [Backend](backend/README.md)
- [Frontend](frontend/README.md)
- [Supabase](supabase/README.md)
- [n8n](n8n/README.md)

## Licence

MIT — voir [LICENSE](LICENSE).
