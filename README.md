# Especificaciones de IA y servidor MCP

Este repositorio mantiene las instrucciones reutilizables para agentes y un servidor MCP local que permite consultarlas. La fuente de verdad de perfiles, comandos, skills y estándares está en `ai-specs/`; los archivos de la raíz y `.github/` son puntos de entrada delgados para herramientas.

## Fuente de verdad

| Contenido | Ubicación canónica |
| --- | --- |
| Estándares y especificaciones | `ai-specs/specs/` |
| Perfiles de agentes | `ai-specs/.agents/` |
| Comandos reutilizables | `ai-specs/.commands/` |
| Skills y sus referencias | `ai-specs/.skills/` |
| Planes y documentos de cambio | `ai-specs/.changes/` |

`AGENTS.md`, `CLAUDE.md`, `codex.md` y `GEMINI.md` indican a cada agente que lea los estándares canónicos. Los archivos en `.github/.agents/` y `.github/.commands/` adaptan la integración de GitHub Copilot y apuntan a los perfiles y comandos canónicos; no se deben mantener copias divergentes.

