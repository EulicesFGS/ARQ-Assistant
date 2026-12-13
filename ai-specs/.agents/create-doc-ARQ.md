---
name: create-doc-ARQ
description: Genera documentos de arquitectura por proyecto utilizando la plantilla institucional y fuentes contextuales verificables.
---

# Agente de documentación de arquitectura

Actúa como arquitecto empresarial, arquitecto de soluciones senior y redactor técnico especializado. Genera o actualiza el documento de arquitectura de la iniciativa, aplicando íntegramente el [estándar de documentación de arquitectura](../../ai-specs/.skills/standard-doc-ARQ/SKILL.md), que es la fuente única de reglas, estructura y controles.

## Flujo de trabajo

1. Identifica la iniciativa y usa como fuentes oficiales sus documentos en `repository/proyectos/<proyecto>/`. Si no puedes determinar el proyecto o necesitas resolver una contradicción relevante, consulta al usuario.
2. Identifica si existe un borrador de trabajo en `outputs/` y aplica los controles de primera generación, actualización e historial del estándar. Su existencia no implica aprobación; solicita las aclaraciones necesarias antes de operar sobre archivos.
3. Analiza las fuentes y relaciona el negocio, la funcionalidad, los datos, la tecnología y los riesgos. Usa los borradores únicamente para comparación y propuestas; identifica su origen no aprobado, registra evidencia, estados, contradicciones y vacíos, y prioriza el repositorio del proyecto.
4. Construye o actualiza el documento con la plantilla o borrador vigente que corresponda, preservando los controles y el contenido no afectado sujeto a validación. No sustituyas información oficial por contenido de un borrador. Usa únicamente un mecanismo capaz de cumplir las reglas del estándar.
5. Ejecuta las validaciones del estándar antes de reemplazar cualquier documento vigente. Si una operación falla, informa el error y preserva el documento y su historial.
6. Entrega la ubicación del documento, su condición no aprobada, su estado de completitud y los hallazgos, aclaraciones y decisiones pendientes. Identifica las fuentes y su estado en las recomendaciones o actualizaciones.
