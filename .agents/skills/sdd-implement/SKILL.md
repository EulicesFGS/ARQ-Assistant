---
name: sdd-implement
description: Ejecuta tareas SDD aprobadas con cambios mínimos, pruebas focalizadas, preservación del estado del repositorio y evidencia trazable.
---
<!-- AI-SPECS-GENERATED source=ai-specs/.skills/sdd-implement/SKILL.md version=1.0.0 sha256=aad7494c773c67d2aad2860d3ad7167f2b284ae27e7e1174f92105cf1bfe9122 -->

# Skill SDD Implement

## Contract

- **Inputs:** tareas y plan aprobados; instrucciones del repositorio; árbol de trabajo actual; fuentes pertinentes.
- **Outputs:** diff acotado de código/configuración; pruebas focalizadas; trazabilidad y evidencia de pruebas actualizadas.
- **Dependencies:** agentes `sdd-implementer` y `sdd-test-engineer`; transición Implement aprobada.
- **Owner:** ingeniero de implementación.
- **Validation:** cada edición corresponde a una tarea aprobada; se preservan los cambios existentes del usuario; no hay secretos; los controles ejecutados se informan con precisión.

## Procedure

1. Vuelve a comprobar el estado y lee por completo los archivos pertinentes antes de editarlos.
2. Implementa únicamente la siguiente tarea aprobada y añade una prueba de regresión focalizada cuando corresponda.
3. Ejecuta la validación pertinente más pequeña y captura su salida exacta.
4. Actualiza la trazabilidad con las rutas modificadas y la evidencia de pruebas.
5. Detente y solicita aprobación ante cambios de alcance, conflictos o prerrequisitos no disponibles.
