---
name: sdd-clarify
description: Resuelve ambigüedades relevantes de una especificación SDD mediante preguntas dirigidas a sus responsables y decisiones registradas.
---
<!-- AI-SPECS-GENERATED source=ai-specs/.skills/sdd-clarify/SKILL.md version=1.0.0 sha256=e7065b0a801e867d996e8601386d5a4c6ca45c854f200a930420a9c700da1b35 -->

# Skill SDD Clarify

## Contract

- **Inputs:** borrador de especificación; lista de ambigüedades y riesgos; responsables de las decisiones.
- **Outputs:** aclaraciones respondidas; requisitos actualizados; registro de decisiones y evidencias.
- **Dependencies:** agente `sdd-requirements`; salida de `sdd-specify`.
- **Owner:** analista de requisitos y responsables de requisitos.
- **Validation:** no quedan ambigüedades relevantes bloqueantes; los asuntos no bloqueantes pendientes tienen responsable y fecha límite.

## Procedure

1. Prioriza las ambigüedades según su impacto en el alcance, la seguridad, la arquitectura y la aceptación.
2. Formula preguntas específicas al responsable, con opciones neutrales.
3. Registra la respuesta, el responsable de la decisión, la fecha y los identificadores de requisitos afectados.
4. Actualiza los requisitos únicamente a partir de respuestas aceptadas.
5. Devuelve las decisiones bloqueantes sin resolver a su responsable; no adivines.
