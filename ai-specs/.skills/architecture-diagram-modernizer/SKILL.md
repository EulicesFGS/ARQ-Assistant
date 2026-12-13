---
name: architecture-diagram-modernizer
description: Convierte formatos compatibles en diagramas Draw.io editables y señala incertidumbres.
---

# Modernización de diagramas de arquitectura

Usa el paquete `architecture_diagram_modernizer` y aplica el [estándar de documentación](../../.commands/standard-doc-ARQ.md). El modelo nativo completo de Archi y el reconocimiento visual de iconos cloud no forman parte del motor actual.

## Entradas

- PNG y JPG: detección geométrica heurística y OCR opcional mediante Tesseract. Todos los elementos, relaciones, flechas y direcciones detectados requieren revisión humana. Sin OCR, usa explícitamente `--no-ocr` o `geometry_only=true`; las etiquetas quedan pendientes.
- Draw.io XML: una sola página y capa, comprimida o no, con celdas y relaciones entre nodos. Se rechazan objetos envueltos, posiciones relativas, desplazamientos de etiquetas, extremos sin resolver y otras estructuras no soportadas.
- ArchiMate 3.0 Open Exchange XML: una vista; si existen varias, especifica su identificador. Se conservan los tipos y relaciones en metadatos de Draw.io, pero no se realiza un intercambio completo del modelo.
- Mermaid `flowchart` o `graph`: nodos rectangulares simples, enlaces `-->`, `---` y `-.->`, y etiquetas de enlace. Otros elementos se rechazan explícitamente.

## Ejecución y control

Usa `architecture-diagram-modernizer <entrada> --output <salida.drawio>` y agrega `--report-md` o `--report-html` cuando se soliciten informes. `--recognize-semantics` habilita propuestas basadas en etiquetas explícitas; la herramienta MCP ofrece el argumento equivalente `recognize_semantics=true`. Para comparar modelos usa `architecture-diagram-compare <base> <candidato>`; el informe Markdown sale por stdout y se admiten Mermaid, Draw.io y ArchiMate Open Exchange, no imágenes.

Para proyectos del espacio de trabajo puede usarse la herramienta MCP `modernize_architecture_diagram`; sus rutas están limitadas al espacio de trabajo. Ninguna interfaz sobrescribe salidas existentes.

La clasificación semántica propone proveedores y servicios Azure/AWS/GCP desde etiquetas explícitas; propone C4 y Azure Landing Zone cuando aparecen nombrados, y Foundry agentic cuando Foundry, agente y modelo están conectados por una relación. El nombre Banco Caja Social CDE se reconoce como solución mencionada, no como patrón validado. Estas inferencias no analizan iconos, no certifican una topología ni sustituyen modelos de referencia aprobados; la generación de documentos desde el diagrama sigue pendiente.

La comparación v2.0 informa diferencias estructurales usando IDs estables o nombres únicos y tipo. Los nombres duplicados quedan sin emparejar y se presentan como altas/bajas con advertencia. La comparación no evalúa geometría, estilos, clasificaciones, impacto, deuda técnica ni conformidad arquitectónica; valida manualmente sus resultados antes de usarlos para decisiones.

Consulta las advertencias del informe. La cobertura real no se calcula sin una referencia anotada; no confundas el número de elementos detectados con la cobertura. Las relaciones de imagen se dibujan como propuestas y se debe revisar su origen, destino, trazado y dirección antes de aceptarlas.
