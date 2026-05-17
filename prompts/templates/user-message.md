## Contexte session
{{#if session_id}}
Session : `{{ session_id }}`
{{/if}}

## Message utilisateur
{{ message }}

{{#if context}}
## Contexte additionnel
```json
{{ context | tojson }}
```
{{/if}}
