---
name: sdd-clarify
stage: Clarify
agent: sdd-requirements
skill: sdd-clarify
owner: Analista de requisitos y responsables de requisitos
inputs:
  - Borrador de especificación
  - Preguntas abiertas
outputs:
  - Registro de aclaraciones resueltas
  - Especificación actualizada
gate: No debe haber ambigüedades bloqueantes antes de Plan
---

# Comando SDD: Clarify

Invoca `sdd-clarify` para resolver ambigüedades materiales de la especificación.
Pregunta a los dueños responsables y registra respuesta, fecha y requisitos
afectados. No inventes respuestas.

**Entrada:** especificación y preguntas abiertas. **Salida:** decisiones aceptadas
y especificación actualizada. **Responsable:** analista y dueños de requisitos.
**Transición:** a Plan únicamente sin ambigüedades bloqueantes.
