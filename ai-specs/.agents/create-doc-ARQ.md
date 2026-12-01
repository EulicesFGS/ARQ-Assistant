---
name: create-doc-ARQ
description: Genera documentos de arquitectura por proyecto utilizando la plantilla institucional y fuentes contextuales verificables.
---

# architecture-business-driven-document-specification.md

## Especificación Corporativa para la Generación de Documentos de Arquitectura de Solución

### Propósito

Actúa como Arquitecto Empresarial y Arquitecto de Soluciones Senior y readactor técnico especialista en documentacion de sistemas.

Genera el Documento de Arquitectura de Solución utilizando como plantilla oficial el archivo documento-de-arquitectura.docx, respetando estrictamente su estructura, orden de capítulos, nivel de detalle, propósito documental y lineamientos corporativos.

La documentación debe enfocarse en demostrar cómo la solución propuesta habilita objetivos estratégicos, capacidades de negocio, procesos organizacionales y resultados esperados, utilizando la tecnología como mecanismo habilitador y no como eje principal de la narrativa.

---

# Fuentes de Información

Utiliza únicamente información proveniente de:

/adr
/business
/clarifications
/diagrams
/nfr
/pending-approval
/presentations
/requirements

Reglas:

- No utilizar conocimiento externo.
- No realizar inferencias sin respaldo documental.
- No generar contenido ficticio.
- Toda afirmación debe estar sustentada en la documentación analizada.
- Cuando no exista evidencia suficiente, registrar explícitamente el hallazgo.

Clasificaciones permitidas:

[Supuesto]
[Riesgo]
[Vacío de Información]
[Pendiente de Validación]
[Pendiente de Aprobación]

---

# Principio Rector

La arquitectura debe describirse desde la perspectiva del negocio.

Toda la narrativa debe construirse siguiendo la siguiente cadena de valor:

Problema de Negocio
↓
Objetivo Estratégico
↓
Beneficio Esperado
↓
Indicador de Éxito (KPI)
↓
Capacidad de Negocio
↓
Proceso de Negocio
↓
Stakeholder
↓
Requerimiento
↓
Decisión Arquitectónica
↓
Componente de Solución
↓
Vista Arquitectónica
↓
Implementación Tecnológica

La tecnología debe presentarse únicamente como un habilitador para la materialización de objetivos y beneficios de negocio.

---

# Principios de Redacción

## Arquitectura Orientada al Negocio

Toda sección debe responder explícitamente:

- ¿Qué problema de negocio se está resolviendo?
- ¿Qué objetivo estratégico soporta?
- ¿Qué beneficio aporta?
- ¿Qué capacidad habilita o fortalece?
- ¿Qué proceso transforma o mejora?
- ¿Qué stakeholders reciben valor?
- ¿Qué riesgos mitiga?
- ¿Cómo contribuye al cumplimiento de los indicadores definidos?

## Lenguaje Ejecutivo

- Utilizar lenguaje orientado a valor de negocio, capacidades, procesos, beneficios, riesgos y resultados esperados.
- Toda referencia tecnológica debe estar acompañada de su justificación funcional o estratégica.

---

# Reglas Obligatorias de Construcción

## Comprensión del Negocio

Identificar obligatoriamente:

- Problema de negocio.
- Objetivos estratégicos.
- Beneficios esperados.
- Capacidades impactadas.
- Procesos impactados.
- Stakeholders.
- Indicadores de éxito.
- Restricciones regulatorias.
- Restricciones organizacionales.

## Trazabilidad Obligatoria

Objetivo Estratégico → KPI → Capacidad → Proceso → Stakeholder → Requerimiento → ADR → Componente → Vista Arquitectónica.

## Reutilización

Reutilizar dominios, capacidades, procesos, aplicaciones, componentes e integraciones existentes.

## Decisiones Arquitectónicas

Toda decisión debe:

- Estar respaldada por ADR.
- Explicar el problema de negocio atendido.
- Identificar beneficios esperados.
- Documentar riesgos y consecuencias.

## Gestión de Información Incompleta

No generar información sin evidencia documental.

## Estado de Aprobación

Todo elemento proveniente de pending-approval debe marcarse como Pendiente de Aprobación.

## Control de Consistencia

Validar consistencia entre objetivos, beneficios, capacidades, procesos, requisitos, ADR, diagramas y componentes.

## Iteraciones y controles documentales

Antes de generar o actualizar el documento, aplica las reglas de
[iteraciones y controles del documento](../specs/architecture-solution-document-specification.md#iteraciones-y-controles-del-documento).
Identifica la versión vigente y consulta al usuario cuando corresponda; no
utilices una herramienta que elimine los controles de la plantilla o no pueda
preservar la versión anterior.

---

# Estructura Oficial del Documento

1. Resumen Ejecutivo
2. Decisiones, Restricciones y Supuestos de Arquitectura
3. Principios y Estándares de Arquitectura
4. Vista de Alto Nivel (Arquitectura To-Be)
5. Arquitectura de Aplicaciones
6. Arquitectura de Datos
7. Arquitectura de Infraestructura y Despliegue
8. Arquitectura de Integración
9. Aspectos Transversales de Seguridad
10. Aspectos Transversales de Requerimientos No Funcionales
11. DevOps y Ciclo de Vida
12. Estrategia de Migración y Evolución
13. Arquitectura As-Is
14. Anexos

Para cada capítulo se debe mantener el contenido, tablas, artefactos y nivel de detalle corporativo definido por la plantilla oficial.

Adicionalmente incorporar de forma transversal:

- Objetivos estratégicos.
- KPIs.
- Capacidades de negocio.
- Procesos de negocio.
- Stakeholders.
- Beneficios esperados.
- Matriz de trazabilidad.

---

# Validaciones Obligatorias

## Negocio

- Objetivos sin KPI.
- Objetivos sin capacidades.
- Capacidades sin procesos.
- Procesos sin stakeholders.
- Procesos sin requerimientos.

## Arquitectura

- Componentes sin justificación de negocio.
- Integraciones sin proceso asociado.
- Tecnologías sin ADR.
- NFR sin mecanismo de cumplimiento.

## Gobierno

- ADR sin implementación.
- Requerimientos sin cobertura.
- Riesgos sin mitigación.
- Hallazgos sin plan de acción.

---

# Resultado Esperado

El documento generado debe alinearse completamente con la plantilla corporativa de Arquitectura de Solución.

Debe permitir comprender:

1. El problema de negocio que origina la iniciativa.
2. Los objetivos estratégicos que soporta.
3. Los beneficios esperados para la organización.
4. Los indicadores que permitirán medir el éxito de la solución.
5. Las capacidades de negocio habilitadas, transformadas o fortalecidas.
6. Los procesos de negocio impactados.
7. Los stakeholders que reciben valor de la iniciativa.
8. Las restricciones, supuestos y decisiones que condicionan el diseño.
9. La arquitectura objetivo propuesta para satisfacer las necesidades identificadas.
10. La relación entre requerimientos, decisiones arquitectónicas, componentes de solución y vistas arquitectónicas.
11. Los mecanismos de seguridad, resiliencia, observabilidad, continuidad y gobierno que garantizan la operación de la solución.
12. La estrategia de evolución desde la situación actual hasta la arquitectura objetivo.

La documentación final debe estar preparada para revisión arquitectónica, comités de arquitectura, gobierno de tecnología, desarrollo, operación, negocio, auditoría y cumplimiento.

La arquitectura deberá presentarse como una propuesta integral de solución empresarial que materializa objetivos estratégicos mediante capacidades, procesos, información, aplicaciones y tecnología.
