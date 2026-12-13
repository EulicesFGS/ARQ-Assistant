---
name: sdd-validate
description: Evalúa de forma independiente la integridad de los artefactos SDD, los controles de políticas, los adaptadores, la trazabilidad, las pruebas y la preparación para la publicación.
---
<!-- AI-SPECS-GENERATED source=ai-specs/.skills/sdd-validate/SKILL.md version=1.0.0 sha256=82cf6c0a264b0b1fc688ef11b5f5bdca9c23a07418fef1a9bd31f9e259164fae -->

# Skill SDD Validate

## Contract

- **Inputs:** registro y esquemas canónicos; todos los artefactos del cambio; diff de implementación; evidencia de pruebas.
- **Outputs:** informe de resultado aprobado/fallido/bloqueado; cobertura de requisitos; hallazgos con evidencia y etapa responsable para devolver el cambio.
- **Dependencies:** agentes `sdd-validator` y `sdd-test-engineer`; `ai-specs/sdd/workflows/lifecycle.json`.
- **Owner:** QA/validador independiente.
- **Validation:** no se hacen afirmaciones de aprobación sin respaldo; todos los controles obligatorios se ejecutan o se marcan explícitamente como bloqueados; se registra la aceptación humana.

## Procedure

1. Valida el esquema, los enlaces, los identificadores, el grafo de dependencias y las transiciones del workflow.
2. Verifica que cada requisito tenga evidencia de implementación y pruebas, o una excepción aprobada.
3. Compara los adaptadores generados con la fuente canónica y busca patrones de secretos conocidos.
4. Revisa la salida de las pruebas focalizadas y las aprobaciones humanas aplicables.
5. Informa las limitaciones restantes y determina si el estado es Validated, devolución a una etapa anterior o Blocked.
