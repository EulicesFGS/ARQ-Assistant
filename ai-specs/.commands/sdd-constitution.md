---
name: sdd-constitution
stage: Constitution
agent: sdd-architect
skill: sdd-constitution
owner: Arquitectura y gobernanza
inputs:
  - Release de la política corporativa
  - Contexto del proyecto
outputs:
  - Constitución del proyecto aprobada
  - Registro de herencia de políticas
gate: Se requiere aprobación humana antes de Specify
---

# Comando SDD: Constitution

Invoca `sdd-constitution` para establecer la constitución del proyecto desde la
versión corporativa fijada. Las entradas, salidas, responsabilidades y controles están definidos en
[`ai-specs/.skills/sdd-constitution/SKILL.md`](../.skills/sdd-constitution/SKILL.md)
y [`ai-specs/sdd/workflows/lifecycle.json`](../sdd/workflows/lifecycle.json).

**Salida:** propuesta de constitución y registro de herencia. **Transición:** solo
avanza a Specify con aprobación humana y sin conflictos de política pendientes.
No sobrescribas una constitución existente ni inventes políticas corporativas.
