# Architecture AgentsIA

## Vue d'ensemble

```mermaid
flowchart TB
    subgraph Client
        FE[Frontend Next.js]
    end

    subgraph API
        BE[Backend FastAPI]
        AR[Agent Registry]
        PR[Prompt Loader]
        WF[Workflow Engine]
    end

    subgraph Data
        SB[(Supabase)]
    end

    subgraph Automation
        N8[n8n]
    end

    subgraph External
        LLM[LLM Providers]
    end

    FE -->|REST| BE
    BE --> AR
    BE --> PR
    BE --> WF
    BE --> SB
    BE --> LLM
    WF -->|webhook| N8
    N8 -->|callback| BE
    FE -->|Auth + Realtime| SB
```

## Principes

1. **Modularité** — agents, prompts et workflows sont des artefacts versionnés hors du code métier
2. **Séparation** — backend (logique), frontend (UI), Supabase (données), n8n (automatisation)
3. **Extensibilité** — nouveau agent = entrée `registry.yaml` + prompt + optionnel workflow

## Flux typique

1. L'utilisateur envoie un message via le frontend
2. Le backend résout l'agent via `agents/registry.yaml`
3. Le prompt système est chargé depuis `prompts/system/`
4. La réponse est persistée dans Supabase (`messages`)
5. Si configuré, un workflow n8n est déclenché pour actions post-traitement
