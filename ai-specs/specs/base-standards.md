--- 
Descripción: Este documento contiene todas las reglas y directrices de desarrollo para este proyecto, aplicables a todos los agentes de IA (Claude, Cursor, Codex, Gemini, etc.).

alwaysApply: true

---

## 1. Principios básicos
- **Small tasks, one at a time**: Trabaje siempre paso a paso, de uno en uno. Nunca avance más de un paso.
- **Test-Driven Development**: Comience con pruebas fallidas para cualquier nueva funcionalidad (TDD), según los detalles de la tarea.
- **Type Safety**: Todo el código debe estar completamente tipado.
- **Clear Naming**: Utilice nombres claros y descriptivos para todas las variables y funciones.
- **Incremental Changes**: Prefiera los cambios incrementales y específicos a las modificaciones grandes y complejas.
- **Question Assumptions**: Cuestione siempre las suposiciones e inferencias.
- **Pattern Detection**: Detecte y resalte los patrones de código repetidos.

## 2. Fuente de verdad

Los perfiles de agentes, comandos reutilizables, skills, estándares y especificaciones de IA se mantienen únicamente en `ai-specs/`. Los archivos de configuración de la raíz y de `.github/` son puntos de entrada o adaptadores mínimos: deben apuntar al contenido canónico y no copiar sus instrucciones. Actualice la fuente canónica en `ai-specs/` cuando cambien estas reglas.

## 3. Estándares de idioma
- **Spanish**: Todos los documentos técnicos deben estar siempre en español, incluyendo:
    - ADR Registro de decisiones de arquitectura
    - Documentos de arquitectura
    - Validacion de arquitecturas
    - Documentación (README, guías, documentación de la API)
    - Tickets de Jira (títulos, descripciones, comentarios)
    - Esquemas de datos y nombres de bases de datos
- **English**: Todos los artefactos técnicos deben estar siempre en inglés, incluyendo:
    - Código (variables, funciones, clases, comentarios, mensajes de error, mensajes de registro)    
    - Archivos de configuración y scripts
    - Mensajes de confirmación de Git
    - Nombres y descripciones de las pruebas

## 4. Estándares específicos
Consulte únicamente los estándares y recursos que existen en este repositorio:
- [Estándares de documentación](../../ai-specs/.skills/standard-doc-ARQ/SKILL.md).
- [Skill de diseño de arquitectura ArchiMate](../../ai-specs/.skills/archimate-architecture-design/SKILL.md), cuando la tarea requiera diagramas ArchiMate.

No presuponga estándares de backend, frontend o arquitectura adicionales si no están publicados en `ai-specs`.

## 5. Regla obligatoria para diagramas ArchiMate

Cuando se solicite crear, revisar, probar o modificar un diagrama ArchiMate, se debe utilizar siempre el skill específico del repositorio:

`../../ai-specs/.skills/archimate-architecture-design/SKILL.md`

Este archivo es la fuente de verdad para:

- identificar y aplicar los 10 dominios arquitectónicos;
- clasificar cada componente, servicio, proceso, actor, dato y relación;
- definir la vista ArchiMate y sus relaciones;
- validar que el diagrama conserve la semántica y estructura requerida.

No se deben sustituir esos dominios por agrupaciones funcionales inventadas ni usar únicamente reglas genéricas de Mermaid o ArchiMate. El skill debe leerse antes de diseñar o responder sobre el diagrama.