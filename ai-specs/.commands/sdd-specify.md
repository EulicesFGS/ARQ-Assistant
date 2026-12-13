---
name: sdd-specify
stage: Specify
agent: sdd-requirements
skill: sdd-specify
owner: Analista de requisitos y dueño de negocio
inputs:
  - Constitución aprobada
  - Evidencia del negocio
outputs:
  - Especificación de requisitos
  - Identificadores REQ y criterios de aceptación
gate: Se requiere revisión del dueño de negocio antes de Clarify
---

# Comando SDD: Specify

Invoca `sdd-specify` para producir requisitos `REQ-*` y criterios de aceptación
verificables. Registra evidencia, alcance, exclusiones y riesgos; no decidas
ambigüedades por inferencia.

**Entrada:** constitución aprobada y fuentes de negocio. **Salida:** especificación
revisable. **Responsable:** analista de requisitos y dueño de negocio. **Transición:** a
Clarify cuando el borrador y sus identificadores estén completos.
