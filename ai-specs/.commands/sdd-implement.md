---
name: sdd-implement
stage: Implement
agent: sdd-implementer
skill: sdd-implement
owner: Ingeniero de implementación
inputs:
  - Tareas y plan aprobados
  - Estado del repositorio
outputs:
  - Diff de implementación revisable
  - Evidencia de pruebas
gate: Se requiere aprobación para los cambios de alcance
---

# Comando SDD: Implement

Invoca `sdd-implement` para ejecutar únicamente tareas aprobadas. Diagnostica el
árbol de trabajo, preserva cambios previos, implementa un cambio acotado y ejecuta
los controles pertinentes. No escribas secretos ni afirmes resultados no observados.

**Entrada:** plan y tareas aprobados. **Salida:** diff, pruebas y trazabilidad
actualizada. **Responsable:** ingeniería. **Transición:** a Validate con evidencia
disponible; bloquear ante cambios de alcance no aprobados.
