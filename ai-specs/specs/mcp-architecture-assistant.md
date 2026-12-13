# Especificación del Asistente de Arquitectura MCP

## Propósito

Exponer mediante un servidor MCP las especificaciones canónicas de IA, los perfiles de agentes, los comandos reutilizables y los planes de cambio de `ai-specs`. El modelo conectado se encarga del razonamiento y la redacción; el servidor proporciona herramientas y recursos acotados, y no toma decisiones ni modifica infraestructura de forma autónoma.

## Entorno de ejecución y límites de acceso

- Python 3.11 o posterior con FastMCP de la línea 1.x del MCP Python SDK.
- Transporte SSE en el puerto 8000, configurable mediante `MCP_PORT`.
- `MCP_WORKSPACE_ROOT` define la raíz del espacio de trabajo.
- El servidor escucha dentro del contenedor; por defecto, publica el puerto del host únicamente en loopback.
- Resuelve las rutas antes de leer o escribir y rechaza el acceso fuera del espacio de trabajo.
- Mantén una lista permitida para la lectura de especificaciones canónicas, incluido el estándar de documentación de arquitectura en `ai-specs/.commands`. Las escrituras de planes de cambio se limitan a `ai-specs/changes`.
- Limita el tamaño de las lecturas y escrituras. No sobrescribas planes existentes salvo que se solicite explícitamente.

## Herramientas

| Tool | Purpose |
| --- | --- |
| `list_ai_specs` | Enumera las especificaciones canónicas, los perfiles de agentes, los comandos y los planes de cambio. |
| `read_specification` | Lee una especificación canónica incluida en la lista permitida. |
| `read_agent_definition` | Lee un perfil de `ai-specs/.agents`. |
| `read_reusable_command` | Lee un comando de `ai-specs/.commands`. |
| `read_skill_definition` | Lee el archivo `SKILL.md` principal de `ai-specs/.skills`. |
| `search_context` | Busca secciones de especificaciones canónicas y devuelve fragmentos de sus fuentes. |
| `save_change_plan` | Guarda un plan Markdown revisable únicamente en `ai-specs/.changes`. |
| `validate_ai_specs` | Comprueba los archivos canónicos obligatorios y los enlaces Markdown locales. |
| `read_local_requirements` | Lee un archivo de texto dentro del espacio de trabajo. |
| `save_markdown_file` | Guarda Markdown dentro del espacio de trabajo sin sobrescribir archivos accidentalmente. |
| `validate_mermaid_structure` | Realiza comprobaciones estructurales básicas en bloques Mermaid. |
| `resolve_project` | Resuelve un directorio de proyecto o detecta un único proyecto sin ambigüedad. |
| `list_project_context` | Enumera los archivos de evidencia dentro del directorio `contexto/` del proyecto seleccionado. |
| `read_docx_text` | Extrae párrafos y tablas de un archivo DOCX. |
| `read_pptx_text` | Extrae texto de diapositivas y tablas de un archivo PPTX. |
| `read_project_image` | Devuelve una imagen del espacio de trabajo seleccionado para su inspección visual. |
| `modernize_architecture_diagram` | Convierte un diagrama compatible del espacio de trabajo en un nuevo archivo draw.io y, de forma opcional, genera informes de revisión. |
| `save_architecture_document` | Genera y verifica un documento DOCX de arquitectura a partir de la plantilla institucional. |

Hay alias de compatibilidad en español para las herramientas de lectura local, guardado Markdown y validación Mermaid.

## Recursos y prompts

- `ai-specs://catalog` proporciona una instantánea del catálogo en modo de solo lectura.
- `ai-specs://specs/{name}` proporciona una especificación incluida en la lista permitida.
- `plan_change` guía el análisis de requisitos y el guardado de un borrador de plan revisable.
- `review_ai_specs` guía una revisión documental de solo lectura.

## Flujo de trabajo

1. Enumera las fuentes canónicas y localiza el requisito proporcionado por el usuario.
2. Busca el contexto pertinente y lee los archivos autoritativos de `ai-specs`.
3. Redacta el análisis solicitado, distinguiendo la evidencia de las inferencias.
4. Guarda los planes únicamente en `ai-specs/.changes` y conserva la revisión humana antes de implementar.
5. Ejecuta la validación estática e informa sus limitaciones.

Para generar un documento de arquitectura, resuelve el proyecto seleccionado,
enumera únicamente sus archivos `contexto/`, extrae texto de fuentes DOCX/PPTX
compatibles y guarda el documento final con un mecanismo que preserve la plantilla
oficial y cumpla las [reglas de iteración y control documental](../.commands/standard-doc-ARQ.md#8-iteraciones-y-controles-del-documento).
Si no se especifica un proyecto, resuélvelo solo cuando haya exactamente un
directorio de proyecto que no sea un marcador de posición.

## Limitaciones de validación

- La búsqueda de contexto es léxica y local; no utiliza embeddings.
- Las comprobaciones de Mermaid son estructurales y no renderizan diagramas.
- La validación estática de documentación comprueba rutas, no el significado del negocio ni la corrección arquitectónica.
- Actualmente, `save_architecture_document` reemplaza el cuerpo de la plantilla y no
  conserva sus tablas de control documental ni archiva la salida anterior en
  `outputs/proyectos/<proyecto>/versiones/`. No la uses para el flujo conforme de
  generación documental hasta resolver esas limitaciones.
- El servidor no llama a un LLM ni realiza cambios de código autónomos.
- La reconstrucción de diagramas desde imágenes es heurística y requiere revisión
  humana. El contenedor no incluye Tesseract; el modo solo geométrico deja
  explícitamente pendientes las etiquetas que requieren OCR.
