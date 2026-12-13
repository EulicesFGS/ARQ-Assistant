---
description: Estándar corporativo para generar, validar y mantener documentos de Arquitectura de Soluciones Tecnológicas.
alwaysApply: true
---

# Estándar de documentación de arquitectura

Este comando es la fuente normativa para la documentación de arquitectura: define sus fuentes, redacción, estructura, controles y validaciones. La arquitectura debe explicar cómo la tecnología habilita objetivos, capacidades, procesos y resultados de negocio.

## 1. Principios y trazabilidad

- Comienza por el problema de negocio y relaciona la solución con sus objetivos, beneficios, capacidades y procesos. Presenta la tecnología como habilitador, con su justificación funcional o estratégica.
- Sustenta las afirmaciones en evidencia verificable. No inventes requerimientos, componentes, tecnologías, integraciones, riesgos, dependencias, restricciones, métricas, versiones, puertos, servicios ni decisiones.
- Mantén una definición oficial por componente y reutiliza dominios, capacidades, procesos, aplicaciones e integraciones existentes cuando corresponda. Las vistas deben representar la misma solución y reflejar los cambios que las afecten.
- Considera seguridad, disponibilidad, escalabilidad, mantenibilidad, observabilidad y evolución conforme a la evidencia disponible.
- Mantén la trazabilidad entre problema, objetivo estratégico, beneficio, KPI, capacidad, proceso, stakeholder, requerimiento, ADR, componente, vista e implementación tecnológica. Registra como hallazgo los eslabones sin evidencia o relación identificada; no inventes relaciones para completar la cadena.
- Toda decisión arquitectónica relevante debe estar respaldada por un ADR. Expón el problema atendido, las alternativas, la decisión, su justificación, beneficios, riesgos y consecuencias cuando estén documentados. Una decisión sin ADR es un hallazgo, no una decisión aprobada.

## 2. Fuentes y prioridad

Utiliza como fuente oficial, aprobada y validada los documentos de la iniciativa en `repository/proyectos/<proyecto>/`, incluidos, cuando existan:

`adr/`, `business/`, `clarifications/`, `diagrams/`, `nfr/`, `pending-approval/`, `presentations/` y `requirements/`. Incluyen ADR, requerimientos, historias de usuario, BRD, Business Case, workshops, diagramas y documentación de negocio. Usa también documentación corporativa autorizada y, cuando estén autorizados y sean pertinentes, repositorios, configuraciones, código y fuentes MCP. No sustituyas la evidencia por conocimiento externo o información ficticia.

Esta condición aplica a todos los documentos bajo cada proyecto, independientemente de su nombre o de cuántos proyectos existan. Selecciona las fuentes de la iniciativa correspondiente; no atribuyas a una iniciativa información de otra sin evidencia de su aplicabilidad. La condición aprobada del documento no convierte en aprobada una decisión que su contenido identifique explícitamente como pendiente, ni acredita la aprobación de una persona sin evidencia.

Todos los archivos de `outputs/`, incluidos los vigentes y los históricos en `versiones/`, son artefactos de trabajo no aprobados. No son fuente única de verdad ni evidencia de aprobación o validación. Úsalos únicamente para detectar propuestas de cambio, identificar inconsistencias, comparar versiones y recomendar actualizaciones. Cada uso de contenido de `outputs/` debe identificar su ruta y señalar explícitamente que es **no aprobado**.

Al generar, actualizar, modernizar o validar artefactos, contrasta las propuestas y el contenido de trabajo con las fuentes oficiales del proyecto. Si existe conflicto, prevalece la información del repositorio del proyecto: no sobrescribas ni modifiques datos validados usando contenido de `outputs/`. Registra la diferencia como propuesta pendiente de validación y cita tanto la fuente oficial como el artefacto no aprobado. La ausencia de una fuente oficial no convierte un borrador en hecho validado.

Evalúa la vigencia y aplicabilidad de cada fuente. Para resolver contradicciones entre fuentes del mismo proyecto o entre otras fuentes autorizadas, considera la jerarquía de ADR y arquitecturas vigentes, requerimientos y documentos de negocio, workshops y clarificaciones, y finalmente código y configuraciones. No decidas silenciosamente entre fuentes del mismo nivel; documenta el conflicto y solicita aclaración si afecta una decisión relevante. En toda recomendación o actualización identifica sus documentos de origen y su condición de fuente oficial aprobada o artefacto no aprobado; identifica por separado cualquier otra fuente autorizada y su estado comprobado.

## 3. Análisis y contenido de negocio

Analiza el negocio, la funcionalidad, los datos, la tecnología y los riesgos. Identifica, según la evidencia, problema, objetivos, beneficios, KPI, capacidades, procesos, stakeholders, casos de uso, reglas y eventos; entidades, maestros, datos transaccionales, productores y consumidores; aplicaciones, servicios, APIs, integraciones, bases de datos e infraestructura; y riesgos y dependencias operativos, tecnológicos, de seguridad y continuidad.

Relaciona transversalmente los objetivos, beneficios, KPI, capacidades, procesos y stakeholders con los requerimientos, decisiones y componentes. Mantén una matriz de trazabilidad. Evita repetir en cada sección información que no sea pertinente.

## 4. Redacción, idioma y formato

- Redacta en español, con voz activa, frases directas, terminología precisa y lenguaje ejecutivo orientado a valor. Evita relleno y lenguaje especulativo.
- Conserva en inglés los nombres oficiales de tecnologías, APIs, componentes, servicios cloud, protocolos, frameworks, artefactos y atributos técnicos.
- Distingue hechos confirmados, supuestos, riesgos y pendientes; cita las fuentes suficientes para comprobar las afirmaciones y decisiones.
- La plantilla institucional `repository/template/documento-de-arquitectura.docx` gobierna la estructura, orden, estilos, tablas, controles y formato del documento inicial. En iteraciones preserva el formato y contenido no afectado del documento vigente. No inventes valores de formato que no estén definidos en la plantilla.
- Usa tablas y diagramas cuando correspondan a la plantilla o ayuden a explicar la solución; identifícalos y relaciónalos con su contenido y fuentes. Conserva los artefactos y el nivel de detalle corporativo de cada capítulo.

## 5. Estructura del documento

Respeta la plantilla oficial y sus controles. La estructura de referencia es:

1. **Resumen ejecutivo:** descripción, problema y contexto de negocio, objetivo estratégico, alcance y exclusiones, beneficios y volumetría.
2. **Decisiones, restricciones y supuestos de arquitectura:** decisiones por dominio y ADR; restricciones técnicas, operativas, organizacionales y regulatorias con justificación; supuestos.
3. **Principios y estándares de arquitectura:** principios y estándares aplicados.
4. **Vista de alto nivel (arquitectura To-Be):** descripción, diagrama de contexto, comparación As-Is vs. To-Be y stack tecnológico.
5. **Arquitectura de aplicaciones:** aplicaciones y componentes, responsabilidades, dependencias, patrones y diagramas de componentes o adicionales pertinentes.
6. **Arquitectura de datos:** entidades conceptuales por dominio, fuentes, flujos, persistencia, catálogos, tablas de parámetros y auditoría, retención y ciclo de vida.
7. **Arquitectura de infraestructura y despliegue:** modelo por capas, infraestructura, cloud, middleware, plataformas, ambientes y referencias UACTEC cuando correspondan.
8. **Arquitectura de integración:** sistemas, interfaces, APIs, eventos, mensajería, protocolos y patrones.
9. **Aspectos transversales - Seguridad:** autenticación, autorización, cifrado, secretos, auditoría y cumplimiento regulatorio.
10. **Aspectos transversales - Requerimientos no funcionales:** disponibilidad, resiliencia, rendimiento, escalabilidad, continuidad, recuperación ante desastres y observabilidad: logs, métricas, trazabilidad y alertas.
11. **DevOps y ciclo de vida.**
12. **Estrategia de migración y evolución:** implementación, dependencias y evolución desde la situación actual.
13. **Arquitectura As-Is:** situación actual.
14. **Anexos:** glosario y referencias a ADR, diagramas, estándares y documentación de negocio.

Documenta los requerimientos funcionales y no funcionales, riesgos y mitigaciones, y la trazabilidad en los capítulos, tablas o anexos pertinentes de la plantilla, sin agregar capítulos que alteren su orden. Marca los contenidos sin evidencia como pendientes; no supongas que todos los temas aplican.

## 6. Vistas y diagramas

Alinea la documentación con el modelo 4+1: vistas lógica, de desarrollo, de procesos y física, y escenarios o casos de uso como vista +1. Complementa con la vista de negocio para procesos y capacidades.

Los diagramas deben ser consistentes con los ADR, requerimientos, catálogos y documento, reutilizar los componentes definidos y permitir identificar, cuando exista evidencia, componentes, relaciones, interfaces, responsables y dependencias.

## 7. Estados e información incompleta

Identifica el estado aplicable sin confundir aprobación con tipo de hallazgo:

- Estados: `[Aprobado]`, `[Pendiente de Aprobación]`, `[En Evaluación]`, `[Obsoleto]` y `[Por Definir]`.
- Hallazgos o calificaciones: `[Supuesto]`, `[Riesgo]`, `[Vacío de Información]` y `[Pendiente de Validación]`.

Los documentos bajo `repository/proyectos/<proyecto>/`, incluidos los de `pending-approval/`, son fuentes oficiales aprobadas según la regla de ubicación; conserva el estado explícito de cada decisión o contenido que describan. Los artefactos de `outputs/` son no aprobados y deben identificarse como tales al citarlos. Señala la información no comprobable con la etiqueta que corresponda; un supuesto debe identificarse como tal, nunca como hecho. Los campos pendientes, incluidos los datos de control documental, no deben inventarse.

## 8. Iteraciones y controles del documento

Para cada iniciativa, la salida de trabajo vigente se encuentra en `outputs/proyectos/<proyecto>/` y sigue siendo un borrador no aprobado. Usa la plantilla oficial únicamente cuando se genera el documento por primera vez; si ya existe un borrador vigente, úsalo como base de edición para comparar versiones y proponer actualizaciones, preservando formato, tablas y controles. Contrasta su contenido con las fuentes oficiales del proyecto: conserva el contenido no afectado solo como contenido de trabajo, sin tratarlo como validado; corrige los conflictos conforme a la fuente oficial y señala las propuestas sin respaldo como pendientes de validación. No modifiques fuentes oficiales a partir de un borrador.

- Mantén un único documento de arquitectura vigente en la carpeta del proyecto. Antes de sustituirlo, conserva la versión anterior en la subcarpeta `versiones/`, con un nombre único que no sobrescriba el historial. No archives ni modifiques otros archivos que no se hayan identificado como versiones de ese documento.
- Si existen varios documentos que podrían ser la versión vigente, solicita al usuario que identifique cuál actualizar y cuáles son versiones anteriores antes de moverlos. Si solo existe historial en `versiones/` y no hay documento vigente, solicita orientación; no lo trates como una primera iteración.
- Genera y valida la nueva versión antes de reemplazar la vigente. Si falla la generación, la validación o el archivado, informa el error y conserva el documento vigente y el historial sin pérdida de información. No utilices herramientas que no puedan preservar los controles o la versión anterior.
- En **CONTROL DE CAMBIOS**, conserva intacta la fila de la versión inicial, incluidos su número, fecha y descripción, salvo que el usuario solicite expresamente modificarla. Una iteración del archivo no implica cambiar esa fila ni registrar automáticamente una nueva versión documental.
- En **CONTROL DE DOCUMENTOS**, pregunta al usuario por nombre, cargo y fecha de **ELABORÓ** únicamente al crear el documento por primera vez. Si no proporciona algún dato, identifícalo como pendiente, sin inventarlo. En iteraciones posteriores conserva los datos existentes y no los vuelvas a solicitar, salvo que el usuario pida expresamente modificarlos. No atribuyas revisión ni aprobación sin evidencia.

## 9. Validaciones y criterios de calidad

Antes de entregar, verifica y registra:

- Objetivos sin KPI o capacidades; capacidades sin procesos; procesos sin stakeholders o requerimientos; y eslabones sin trazabilidad.
- Requerimientos sin diseño o componente; componentes duplicados, sin responsabilidad o justificación de negocio; integraciones sin origen, destino, proceso o trazabilidad.
- Decisiones relevantes sin ADR, tecnologías sin ADR aplicable, ADR sin impacto o implementación identificada y contradicciones entre fuentes o vistas.
- Requerimientos no funcionales sin mecanismos de cumplimiento; controles de seguridad o monitoreo ausentes; riesgos sin mitigación y hallazgos sin plan de acción documentado.
- Cobertura de los ADR y requerimientos aplicables, responsables de componentes, dependencias, restricciones y consistencia de diagramas, tablas y referencias.
- Identificación de la fuente y el estado de cada recomendación o actualización; identificación explícita como no aprobado de todo contenido usado de `outputs/`, y resolución de conflictos a favor de las fuentes oficiales del proyecto.
- Conservación de la plantilla o del documento vigente y cumplimiento de las reglas de iteración y controles.

Un documento está completo cuando tiene trazabilidad y cobertura de requerimientos y ADR aplicables, vistas consistentes, integraciones y responsables identificados, riesgos y restricciones tratados y contradicciones resueltas. Si falta evidencia, entrega el documento como **incompleto o pendiente de validación**, con hallazgos y decisiones pendientes explícitos; no afirmes que está aprobado ni completo.

El resultado debe facilitar la revisión de arquitectura, gobierno, implementación, operación, negocio y auditoría, sin ocultar las limitaciones de las fuentes.
