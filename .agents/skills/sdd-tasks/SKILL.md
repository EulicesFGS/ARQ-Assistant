---
name: sdd-tasks
description: Descompone un plan SDD aprobado en tareas acotadas de implementación y pruebas, ordenadas por dependencias y vinculadas a requisitos.
---
<!-- AI-SPECS-GENERATED source=ai-specs/.skills/sdd-tasks/SKILL.md version=1.0.0 sha256=743b138827779998b83bf16d2ecb25eb620d05bf67d050948be59355fdf92a6f -->

# Skill SDD Tasks

## Contract

- **Inputs:** plan aprobado; trazabilidad de requisitos; estrategia de pruebas y convenciones del repositorio.
- **Outputs:** tareas `TASK-*`; grafo de dependencias; evidencia `TEST-*` vinculada.
- **Dependencies:** agente `sdd-planner`; etapa Plan aprobada.
- **Owner:** planificador técnico.
- **Validation:** los identificadores son únicos; las dependencias se resuelven y no forman ciclos; cada requisito tiene cobertura de tareas/pruebas o una excepción aprobada.

## Procedure

1. Descompón el diseño en tareas pequeñas y verificables.
2. Declara explícitamente las dependencias; no las deduzcas del orden de la lista.
3. Vincula las tareas y las pruebas con los requisitos y criterios de aceptación.
4. Identifica las tareas independientes sin promover ediciones paralelas inseguras.
5. Presenta el grafo de tareas para su aprobación antes de la implementación.
