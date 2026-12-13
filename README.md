# Especificaciones de IA y servidor MCP

Este repositorio mantiene las instrucciones reutilizables para agentes y un servidor MCP local que permite consultarlas. La fuente de verdad de perfiles, comandos, skills y estándares está en `ai-specs/`; los archivos de la raíz y `.github/` son puntos de entrada delgados para herramientas.

## Fuente de verdad

| Contenido | Ubicación canónica |
| --- | --- |
| Estándar de documentación de arquitectura | `ai-specs/.commands/standard-doc-ARQ.md` |
| Otras especificaciones | `ai-specs/specs/` |
| Perfiles de agentes | `ai-specs/.agents/` |
| Comandos reutilizables | `ai-specs/.commands/` |
| Skills y sus referencias | `ai-specs/.skills/` |
| Planes y documentos de cambio | `ai-specs/.changes/` |

`AGENTS.md`, `CLAUDE.md`, `codex.md` y `GEMINI.md` indican a cada agente que lea los estándares canónicos. Los archivos en `.github/.agents/` y `.github/.commands/` adaptan la integración de GitHub Copilot y apuntan a los perfiles y comandos canónicos; no se deben mantener copias divergentes.


# Architecture Diagram Modernizer

El agente y la [skill](ai-specs/.skills/architecture-diagram-modernizer/SKILL.md) utilizan un paquete Python local para generar diagramas Draw.io editables desde imágenes, Draw.io, una vista ArchiMate Open Exchange o el subconjunto de Mermaid descrito en la skill. El código experimental anterior en `src/desing/` permanece sin migrar.

## Instalación y uso

En un entorno virtual Python 3.11 o posterior:

```powershell
python -m pip install -e ".\src[image]"
architecture-diagram-modernizer .\entrada.mmd --output .\salida.drawio --recognize-semantics --report-md .\informe.md --report-html .\informe.html
```

Para imágenes, instala Tesseract por separado y asegúrate de que esté en `PATH`, o indica su ruta con `--tesseract`. Selecciona un idioma instalado con `--language`, por ejemplo `spa`. Si no está disponible, utiliza `--no-ocr` para obtener únicamente geometría candidata y etiquetas pendientes.

La herramienta MCP `modernize_architecture_diagram` acepta rutas dentro del espacio de trabajo; su opción `geometry_only` equivale a `--no-ocr`. El contenedor instala las dependencias de imagen, pero no incluye Tesseract. La CLI y la herramienta MCP rechazan sobrescribir archivos existentes.

## Alcance y limitaciones

Las imágenes se procesan con heurísticas: nodos, contenedores, rutas y flechas pueden omitirse o detectarse incorrectamente. Las conexiones se exportan como propuestas para revisión humana. La cobertura real no se calcula sin una referencia anotada. En la imagen de referencia utilizada durante el desarrollo aún quedaron grupos de líneas sin asociar; por ello, los umbrales de aceptación de v1.2 no están certificados y no se garantiza la reconstrucción completa de diagramas complejos.

La referencia geométrica anotada para la puerta de aceptación v1.2 está en `src/tests/fixtures/architecture-diagram-v12-reference.json`. La imagen no se incluye en el repositorio; para ejecutar la comparación local:

```powershell
$env:ARQ_V12_REFERENCE_IMAGE = "C:\ruta\referencia.jpg"
python -m pytest .\src\tests\test_diagram_reference.py -q
```

La prueba se omite si no se define la variable. La anotación es provisional y la extracción medida actualmente no cumple los umbrales de relaciones ni flechas; el OCR permanece fuera de esta validación geométrica.

## v1.3: primera entrega de clasificación semántica propuesta

La opción `--recognize-semantics` (o `recognize_semantics=true` por MCP) propone Azure, AWS/GCP y servicios cloud a partir de sus nombres explícitos; propone C4 cuando el nombre del diagrama o las etiquetas lo mencionan y Azure Landing Zone cuando aparece en una etiqueta; y reconoce Foundry agentic solo si hay etiquetas de Foundry, agente y modelo conectadas por una relación. Banco Caja Social CDE se reconoce únicamente como nombre, no como patrón validado. Las anotaciones incluyen confianza y evidencia, quedan marcadas como propuestas y se conservan en metadatos Draw.io. Los tipos importados de ArchiMate se registran como información del formato fuente.

Esta entrega no reconoce iconos visuales ni valida topologías cloud. Tampoco certifica patrones C4, Azure Landing Zone, Foundry o Banco Caja Social CDE. El modernizador no transforma automáticamente estas clasificaciones en un documento; el MCP `save_architecture_document` es independiente y requiere secciones y fuentes proporcionadas. Para validar patrones o generar documentación desde el diagrama se requieren modelos de referencia y evidencia aprobados; no se infieren componentes o decisiones a partir del nombre de un patrón.

El importador Draw.io admite una página y una capa y rechaza estructuras no soportadas, como celdas envueltas en objetos, posiciones relativas y relaciones sin extremos. El importador ArchiMate conserva el contenido de una vista, no todo el modelo ni todos sus metadatos. Mermaid admite un subconjunto limitado; consulte la skill antes de convertir.

## v2.0: primera capacidad de comparación estructural

El comando `architecture-diagram-compare <base> <candidato>` genera un informe Markdown por stdout para diagramas Mermaid, Draw.io o ArchiMate Open Exchange. Compara etiquetas, tipos, contención y relaciones dirigidas; empareja primero identificadores estables y luego nombres únicos con tipo coincidente. Si los nombres duplicados hacen ambiguo el emparejamiento, informa la ambigüedad y no une los elementos automáticamente. Para evitar resultados basados en extracción no revisada, el comando no acepta imágenes.

La comparación ignora geometría, estilos y clasificaciones semánticas propuestas; no determina impacto, deuda técnica ni validez arquitectónica. Esta es una primera capacidad v2.0, no la entrega completa de reconocimiento con YOLO/LayoutParser, embeddings, generación HLD/C4/ArchiMate ni agente conversacional.