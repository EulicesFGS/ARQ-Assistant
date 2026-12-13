---
name: sdd-plan
stage: Plan
agent: sdd-architect
skill: sdd-plan
owner: Arquitecto de solución
inputs:
  - Especificación aprobada
  - Registro de aclaraciones
  - Diagnóstico del repositorio
outputs:
  - Plan técnico
  - Decisiones de arquitectura y estrategia de verificación
gate: Se requiere aprobación humana del plan antes de Tasks
---

# Comando SDD: Plan

Invoca `sdd-plan` para formular arquitectura y plan técnico desde requisitos y
evidencia del repositorio. Registra alternativas, riesgos, dependencias, decisiones
y estrategia de verificación.

**Entrada:** especificación aprobada, clarificaciones, constitución y diagnóstico.
**Salida:** plan revisable. **Responsable:** arquitecto de solución. **Transición:** a
Tasks solo con aprobación humana del plan.
