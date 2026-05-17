# Agents

Définitions et métadonnées des agents IA du projet.

| Fichier | Rôle |
|---------|------|
| `registry.yaml` | Catalogue central (id, modèle, prompt, outils) |
| `schemas/` | Schémas JSON des entrées/sorties par agent |
| `examples/` | Configurations d'exemple pour tests |

Le backend charge `registry.yaml` au démarrage. Chaque agent référence un prompt dans `prompts/` et optionnellement un workflow dans `workflows/`.
