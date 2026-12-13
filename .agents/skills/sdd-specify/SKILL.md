---
name: sdd-specify
description: Convierte la evidencia del negocio en requisitos acotados, medibles y trazables, y en una especificación de funcionalidad revisable.
---
<!-- AI-SPECS-GENERATED source=ai-specs/.skills/sdd-specify/SKILL.md version=1.0.0 sha256=c461c6cb6a6db4f828bd6435a37051bfea5b9f8afd593a0968e9b5c1cf4c3915 -->

# Skill SDD Specify

## Contract

- **Inputs:** evidencia del usuario y del negocio; constitución aprobada; requisitos existentes del proyecto.
- **Outputs:** especificación de funcionalidad; identificadores únicos `REQ-*`; alcance, exclusiones, escenarios y criterios de aceptación.
- **Dependencies:** agente `sdd-requirements`; `ai-specs/sdd/schemas/traceability.schema.json`.
- **Owner:** analista de requisitos junto con el dueño de negocio.
- **Validation:** cada requisito tiene una fuente, un responsable y criterios de aceptación medibles; no se inventan políticas ni comportamientos.

## Procedure

1. Registra el problema y los resultados esperados antes de proponer una implementación.
2. Clasifica las afirmaciones como evidencia, supuesto, propuesta o pregunta sin resolver.
3. Asigna identificadores estables y criterios de aceptación medibles.
4. Identifica exclusiones, dependencias, riesgos y aspectos de privacidad y seguridad.
5. Entrega la especificación al dueño de negocio para su revisión; no inicies Plan hasta que la acepte.
