---
name: sdd-tasks
stage: Tasks
agent: sdd-planner
skill: sdd-tasks
owner: Planificador técnico
inputs:
  - Plan aprobado
  - Trazabilidad de requisitos
outputs:
  - Tareas ordenadas por dependencias
  - Mapeo de pruebas
gate: Se requiere aprobación de las tareas antes de Implement
---

# Comando SDD: Tasks

Invoca `sdd-tasks` para descomponer el plan aprobado en tareas `TASK-*` ordenadas
por dependencias y pruebas `TEST-*` vinculadas a requisitos.

**Entrada:** plan aprobado. **Salida:** grafo de trabajo verificable. **Responsable:**
planificador técnico. **Transición:** a Implement con dependencias válidas,
cobertura completa y aprobación de tareas.
