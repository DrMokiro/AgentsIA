# Supabase

## Prérequis

- [Supabase CLI](https://supabase.com/docs/guides/cli)
- Compte Supabase (cloud) ou stack locale

## Commandes

```bash
# Initialiser (déjà fait si ce dossier existe)
supabase init

# Démarrer Postgres + Auth + Studio en local
supabase start

# Appliquer les migrations
supabase db push

# Lier au projet cloud
supabase link --project-ref YOUR_PROJECT_REF
```

## Schéma

Les migrations dans `migrations/` créent :

- `profiles` — profils utilisateurs
- `conversations` — sessions de chat
- `messages` — historique des échanges
- `agent_runs` — logs d'exécution agents

Variables à renseigner dans `.env` : `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`.
