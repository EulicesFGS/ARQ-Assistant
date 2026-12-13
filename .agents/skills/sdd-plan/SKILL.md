---
name: sdd-plan
description: Diseña y revisa un plan de implementación basado en evidencia después de aprobar los requisitos y las aclaraciones.
---
<!-- AI-SPECS-GENERATED source=ai-specs/.skills/sdd-plan/SKILL.md version=1.0.0 sha256=6ac54ff70bb620c939c5670066f5a4f695f283bca1ab814b6d1547b71bad9ccf -->

# Skill SDD Plan

## Contract

- **Inputs:** especificación aprobada; constitución; registro de aclaraciones; diagnóstico del repositorio; políticas aplicables.
- **Outputs:** plan de arquitectura e implementación; propuestas de decisiones; riesgos; estrategia de verificación.
- **Dependencies:** agente `sdd-architect`; `ai-specs/sdd/workflows/lifecycle.json`.
- **Owner:** arquitecto de solución.
- **Validation:** los requisitos se relacionan con el diseño; las alternativas y los riesgos son explícitos; se registra la aprobación humana del plan.

## Procedure

1. Inspecciona la evidencia pertinente del repositorio y preserva el trabajo existente.
2. Identifica límites arquitectónicos, interfaces, datos, seguridad, operaciones y restricciones.
3. Compara alternativas viables y documenta sus compensaciones.
4. Vincula cada decisión y componente propuestos con los identificadores de requisitos.
5. Solicita aprobación antes de descomponer tareas o implementar.
