# n8n — Automatisation

Intégration des workflows d'automatisation avec la plateforme AgentsIA.

## Démarrage local

```bash
# Via Docker Compose (racine du projet)
docker compose up n8n -d

# Interface : http://localhost:5678
```

## Structure

| Dossier | Usage |
|---------|--------|
| `workflows/` | Exports JSON des workflows (versionnés) |
| `credentials/` | **Non versionné** — modèles uniquement |

## Workflows prévus

1. **AgentsIA - Multi Agent** — déclenché par webhook backend
2. **AgentsIA - Notify** — notifications (email, Slack, etc.)

## Configuration

Dans `.env` :

```
N8N_WEBHOOK_BASE_URL=http://localhost:5678
N8N_WEBHOOK_SECRET=votre-secret
```

Mapper les webhooks dans `workflows/mappings/n8n-webhooks.yaml`.

## Import

1. Créer le workflow dans l'UI n8n
2. Exporter en JSON → `n8n/workflows/`
3. Documenter le `webhook_path` dans le mapping YAML
