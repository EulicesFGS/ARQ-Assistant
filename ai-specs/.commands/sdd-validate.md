---
name: sdd-validate
stage: Validate
agent: sdd-validator
skill: sdd-validate
owner: QA y validador independiente
inputs:
  - Artefactos SDD aprobados
  - Diff de implementación y resultados de pruebas
outputs:
  - Informe de validación
  - Cobertura de requisitos
gate: Solo se declara Validated cuando pasan los controles y aprobaciones obligatorios
---

# Comando SDD: Validate

Invoca `sdd-validate` como revisión independiente. Comprueba esquemas, enlaces,
trazabilidad requisito-tarea-código-prueba, transiciones, políticas, secretos
conocidos, adaptadores y evidencia de tests.

**Entrada:** artefactos aprobados, diff y resultados de ejecución. **Salida:**
informe Aprobado/Fallido/Bloqueado y cobertura. **Responsable:** QA/validador independiente.
**Transición:** Validated solo si todos los controles obligatorios y aprobaciones
están completos; de lo contrario, retorna a la etapa responsable.
