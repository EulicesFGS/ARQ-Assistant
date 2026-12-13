---
name: sdd-constitution
description: Establece o actualiza la constitución del proyecto heredando la gobernanza corporativa fijada y registrando los principios aprobados del proyecto.
---
<!-- AI-SPECS-GENERATED source=ai-specs/.skills/sdd-constitution/SKILL.md version=1.0.0 sha256=891982dac7708dbf64d554022b7c20e1d7a7032426eca19f0dedefd1839f718f -->

# Skill SDD Constitution

## Contract

- **Inputs:** release de la política corporativa; contexto del proyecto; constituciones y ADR existentes.
- **Outputs:** propuesta de constitución del proyecto; registro de herencia de fuentes/versiones; conflictos de políticas sin resolver.
- **Dependencies:** `ai-specs/sdd/architecture.md`; `ai-specs/sdd/registry.json`.
- **Owner:** arquitectura y gobernanza.
- **Validation:** los controles corporativos permanecen sin cambios; cada principio tiene una fuente o está marcado como propuesta; se registra la aprobación humana.

## Procedure

1. Lee la release corporativa y la evidencia pertinente del proyecto.
2. Separa las restricciones obligatorias, los principios del proyecto, los supuestos y las aprobaciones pendientes.
3. Propón únicamente reglas de proyecto adicionales o más restrictivas.
4. Registra las versiones fijadas y los conflictos sin resolver.
5. No consideres aprobada la constitución; solicita la revisión del responsable autorizado.
