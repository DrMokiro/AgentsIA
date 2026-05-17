# Prompts

Bibliothèque versionnée des instructions système et templates.

```
prompts/
├── system/       # Instructions système par agent
├── templates/    # Templates Jinja2 / variables {{var}}
└── fragments/    # Blocs réutilisables (sécurité, format, etc.)
```

Convention : un fichier `.md` par agent dans `system/`, référencé dans `agents/registry.yaml`.
