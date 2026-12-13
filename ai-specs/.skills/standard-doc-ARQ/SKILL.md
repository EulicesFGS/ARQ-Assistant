# Skill: Estándar de documentación de arquitectura

## Propósito

Este comando constituye la fuente normativa para generar,
actualizar, modernizar y validar documentación de Arquitectura
de Soluciones Tecnológicas.

Define las fuentes autorizadas, los principios de redacción,
la estructura documental, los controles de trazabilidad,
las reglas de mantenimiento y los criterios de validación.

La documentación debe explicar cómo la tecnología habilita
objetivos, capacidades, procesos y resultados de negocio.

Aplica las siguientes reglas sin inventar información,
modificar estados documentales ni sustituir evidencia
por supuestos.

---

# Objetivo

El objetivo de este estándar es garantizar que la documentación de Arquitectura de Soluciones Tecnológicas sea consistente, verificable y alineada con los objetivos de negocio, facilitando la toma de decisiones informadas y la trazabilidad de los elementos arquitectónicos.

## 1. Principios y trazabilidad

### 1.1. Orientación al negocio

Comienza por el problema de negocio y relaciona la solución
con sus objetivos, beneficios, capacidades y procesos.

Presenta la tecnología como habilitador de resultados
de negocio, con su justificación funcional o estratégica.

### 1.2. Arquitectura basada en evidencia

Sustenta las afirmaciones en evidencia verificable.

No inventes:

- Requerimientos.
- Componentes.
- Tecnologías.
- Integraciones.
- Riesgos.
- Dependencias.
- Restricciones.
- Métricas.
- Versiones.
- Puertos.
- Servicios.
- Decisiones arquitectónicas.

### 1.3. Consistencia y reutilización

Mantén una definición oficial por componente.

Reutiliza los elementos existentes cuando corresponda:

- Dominios.
- Capacidades.
- Procesos.
- Aplicaciones.
- Integraciones.

Las vistas deben representar la misma solución
y reflejar los cambios que las afecten.

### 1.4. Atributos de calidad

Considera, conforme a la evidencia disponible:

- Seguridad.
- Disponibilidad.
- Escalabilidad.
- Mantenibilidad.
- Observabilidad.
- Evolución tecnológica.

### 1.5. Trazabilidad arquitectónica

Mantén la trazabilidad entre:

1. Problema de negocio.
2. Objetivo estratégico.
3. Beneficio.
4. KPI.
5. Capacidad.
6. Proceso.
7. Stakeholder.
8. Requerimiento.
9. ADR.
10. Componente.
11. Vista.
12. Implementación tecnológica.

La trazabilidad debe construirse sobre los elementos
aplicables y respaldados por evidencia.

Cuando no exista información suficiente para establecer
una relación requerida:

- Registra el hallazgo correspondiente.
- Identifica la información faltante.
- No inventes relaciones ni elementos.

Registra como hallazgo los eslabones sin evidencia
o sin relación identificada.

### 1.6. Decisiones arquitectónicas

Toda decisión arquitectónica relevante debe estar
respaldada por un ADR.

Cuando estén documentados, identifica:

- Problema atendido.
- Alternativas.
- Decisión.
- Justificación.
- Beneficios.
- Riesgos.
- Consecuencias.

Una decisión sin ADR constituye un hallazgo,
no una decisión aprobada.

Para determinar si una decisión requiere ADR,
verifica su relevancia arquitectónica conforme
a los estándares y decisiones documentados
de la iniciativa.

Si no existe evidencia suficiente para determinarlo,
registra el hallazgo y solicita validación.

Verifica la existencia de ADR para las decisiones
arquitectónicas relevantes y para las tecnologías
cuando exista una decisión arquitectónica aplicable
que requiera dicho respaldo.

---

## 2. Fuentes y prioridad

### 2.1. Fuentes oficiales del proyecto

Utiliza como fuente oficial, aprobada y validada
los documentos de la iniciativa ubicados en:

`repository/proyectos/<proyecto>/`

Incluye, cuando existan:

- `adr/`
- `business/`
- `clarifications/`
- `diagrams/`
- `nfr/`
- `pending-approval/`
- `presentations/`
- `requirements/`

Estas fuentes pueden contener:

- ADR.
- Requerimientos.
- Historias de usuario.
- BRD.
- Business Case.
- Workshops.
- Diagramas.
- Documentación de negocio.

Utiliza también documentación corporativa autorizada
y, cuando estén autorizados y sean pertinentes:

- Repositorios.
- Configuraciones.
- Código.
- Fuentes MCP.

No sustituyas la evidencia por conocimiento externo
ni por información ficticia.

### 2.2. Alcance y condición de aprobación

Esta condición aplica a todos los documentos ubicados
bajo cada proyecto, independientemente de su nombre
o de la cantidad de proyectos existentes.

Selecciona las fuentes correspondientes
a la iniciativa analizada.

No atribuyas información de una iniciativa a otra
sin evidencia de su aplicabilidad.

La condición de fuente oficial, aprobada y validada
se determina por la ubicación del documento,
conforme a este estándar.

Sin embargo, esta condición no modifica
el estado explícito de las decisiones,
requerimientos, aprobaciones individuales
u otros elementos contenidos en él.

Cada elemento conserva el estado indicado
por su fuente.

La condición aprobada del documento no convierte
en aprobada una decisión que su contenido identifique
explícitamente como pendiente.

Tampoco acredita la aprobación de una persona
sin evidencia.

### 2.3. Artefactos de trabajo no aprobados

Todos los archivos ubicados en:

`outputs/`

incluidos los documentos vigentes y los históricos
almacenados en:

`versiones/`

son artefactos de trabajo no aprobados.

No constituyen una fuente única de verdad
ni evidencia de aprobación o validación.

Pueden utilizarse para:

- Detectar propuestas de cambio.
- Identificar inconsistencias.
- Comparar versiones.
- Recomendar actualizaciones.

Cuando exista un documento vigente, también podrá
utilizarse como base de edición conforme a la sección 8.3,
exclusivamente para preservar su estructura, formato,
controles y contenido de trabajo.

Este uso no modifica su condición de artefacto
no aprobado ni lo convierte en evidencia de validación.

Cada uso de contenido procedente de `outputs/`
debe identificar su ruta y señalar explícitamente:

**[No aprobado]**

### 2.4. Contraste de información

Al generar, actualizar, modernizar o validar
artefactos, contrasta las propuestas y el contenido
de trabajo con las fuentes oficiales del proyecto.

Si existe un conflicto entre una fuente oficial
y un artefacto no aprobado:

1. Identifica la fuente oficial.
2. Identifica el artefacto no aprobado.
3. Registra la diferencia.
4. Conserva la información validada.
5. Señala la propuesta pendiente de validación.

No sobrescribas ni modifiques datos validados
utilizando contenido de `outputs/`.

La ausencia de una fuente oficial no convierte
un borrador en un hecho validado.

### 2.5. Vigencia y jerarquía de fuentes

Evalúa la vigencia y aplicabilidad de cada fuente.

Para resolver contradicciones entre fuentes del mismo
proyecto o entre otras fuentes autorizadas, considera
la siguiente jerarquía:

1. ADR y arquitecturas vigentes.
2. Requerimientos y documentos de negocio.
3. Workshops y clarificaciones.
4. Código y configuraciones.

No decidas silenciosamente entre fuentes
del mismo nivel.

Cuando dos fuentes oficiales del mismo nivel
contengan información contradictoria y no exista
evidencia suficiente para determinar cuál prevalece:

1. Registra ambas referencias.
2. Identifica el conflicto.
3. Documenta su impacto.
4. Solicita aclaración si afecta
   una decisión relevante.

No selecciones una fuente arbitrariamente.

Los conflictos entre fuentes oficiales deben
tratarse conforme a esta jerarquía y a las reglas
de aclaración establecidas.

### 2.6. Trazabilidad de las fuentes

En toda recomendación o actualización:

- Identifica los documentos de origen.
- Indica su condición de fuente oficial aprobada
  o artefacto no aprobado.
- Identifica por separado otras fuentes autorizadas.
- Registra el estado comprobado de dichas fuentes.

Cuando esté disponible, incluye la ruta y la referencia
al contenido utilizado.

No inventes metadatos que no estén disponibles.

---

## 3. Análisis y contenido de negocio

Analiza la solución desde las perspectivas
de negocio, funcionalidad, datos, tecnología
y riesgos.

### 3.1. Negocio

Identifica, según la evidencia:

- Problema.
- Objetivos.
- Beneficios.
- KPI.
- Capacidades.
- Procesos.
- Stakeholders.
- Casos de uso.
- Reglas.
- Eventos.

### 3.2. Datos

Identifica:

- Entidades.
- Datos maestros.
- Datos transaccionales.
- Productores.
- Consumidores.

### 3.3. Tecnología

Identifica:

- Aplicaciones.
- Servicios.
- APIs.
- Integraciones.
- Bases de datos.
- Infraestructura.

### 3.4. Riesgos y dependencias

Identifica riesgos y dependencias:

- Operativos.
- Tecnológicos.
- De seguridad.
- De continuidad.

### 3.5. Relaciones transversales

Relaciona:

- Objetivos.
- Beneficios.
- KPI.
- Capacidades.
- Procesos.
- Stakeholders.
- Requerimientos.
- Decisiones.
- Componentes.

Mantén una matriz de trazabilidad.

Evita repetir información en secciones
donde no resulte pertinente.

---

## 4. Redacción, idioma y formato

### 4.1. Redacción

Redacta en español utilizando:

- Voz activa.
- Frases directas.
- Terminología precisa.
- Lenguaje ejecutivo.
- Orientación al valor.

Evita:

- Relleno.
- Ambigüedades.
- Lenguaje especulativo.

### 4.2. Terminología técnica

Conserva en inglés los nombres oficiales de:

- Tecnologías.
- APIs.
- Componentes.
- Servicios cloud.
- Protocolos.
- Frameworks.
- Artefactos.
- Atributos técnicos.

### 4.3. Calidad de la información

Distingue explícitamente:

- Hechos confirmados.
- Supuestos.
- Riesgos.
- Pendientes.

Cita las fuentes suficientes para comprobar
las afirmaciones y decisiones.

### 4.4. Plantilla institucional

La plantilla oficial es:

`repository/template/documento-de-arquitectura.docx`

Esta plantilla gobierna:

- Estructura.
- Orden.
- Estilos.
- Tablas.
- Controles.
- Formato.

En la primera generación, utiliza la plantilla
institucional.

En iteraciones posteriores, utiliza el documento
vigente como base de edición y conserva su estructura,
estilos, tablas y controles.

Mantén como referencia las disposiciones
de la plantilla oficial.

Cuando el documento vigente presente diferencias
frente a la plantilla institucional:

1. Identifica las diferencias.
2. Conserva los controles documentales.
3. Preserva el contenido no afectado.
4. No realices modificaciones estructurales
   ajenas al alcance de la actualización
   sin identificar su impacto.

No inventes valores de formato
que no estén definidos en la plantilla.

### 4.5. Tablas y diagramas

Utiliza tablas y diagramas cuando:

- Lo requiera la plantilla.
- Faciliten la explicación de la solución.

Identifica los artefactos y relaciónalos
con su contenido y sus fuentes.

Conserva el nivel de detalle corporativo
correspondiente a cada capítulo.

---

## 5. Estructura del documento

Respeta la plantilla oficial,
su estructura, orden y controles.

La estructura de referencia es:

### 5.1. Resumen ejecutivo

Incluye:

- Descripción.
- Problema y contexto de negocio.
- Objetivo estratégico.
- Alcance.
- Exclusiones.
- Beneficios.
- Volumetría.

### 5.2. Decisiones, restricciones y supuestos
de arquitectura

Incluye:

- Decisiones por dominio.
- ADR.
- Restricciones técnicas.
- Restricciones operativas.
- Restricciones organizacionales.
- Restricciones regulatorias.
- Justificaciones.
- Supuestos.

### 5.3. Principios y estándares de arquitectura

Documenta los principios y estándares aplicados.

### 5.4. Vista de alto nivel: arquitectura To-Be

Incluye:

- Descripción.
- Diagrama de contexto.
- Comparación As-Is vs. To-Be.
- Stack tecnológico.

### 5.5. Arquitectura de aplicaciones

Incluye:

- Aplicaciones.
- Componentes.
- Responsabilidades.
- Dependencias.
- Patrones.
- Diagramas de componentes.
- Diagramas adicionales pertinentes.

### 5.6. Arquitectura de datos

Incluye:

- Entidades conceptuales por dominio.
- Fuentes.
- Flujos.
- Persistencia.
- Catálogos.
- Tablas de parámetros.
- Auditoría.
- Retención.
- Ciclo de vida.

### 5.7. Arquitectura de infraestructura y despliegue

Incluye:

- Modelo por capas.
- Infraestructura.
- Cloud.
- Middleware.
- Plataformas.
- Ambientes.
- Referencias UACTEC cuando correspondan.

### 5.8. Arquitectura de integración

Incluye:

- Sistemas.
- Interfaces.
- APIs.
- Eventos.
- Mensajería.
- Protocolos.
- Patrones.

### 5.9. Aspectos transversales: Seguridad

Incluye:

- Autenticación.
- Autorización.
- Cifrado.
- Secretos.
- Auditoría.
- Cumplimiento regulatorio.

### 5.10. Aspectos transversales:
Requerimientos no funcionales

Incluye:

- Disponibilidad.
- Resiliencia.
- Rendimiento.
- Escalabilidad.
- Continuidad.
- Recuperación ante desastres.
- Observabilidad.
- Logs.
- Métricas.
- Trazabilidad.
- Alertas.

### 5.11. DevOps y ciclo de vida

Documenta DevOps y el ciclo de vida
conforme a la información disponible.

### 5.12. Estrategia de migración y evolución

Incluye:

- Implementación.
- Dependencias.
- Evolución desde la situación actual.

### 5.13. Arquitectura As-Is

Documenta la situación actual.

### 5.14. Anexos

Incluye:

- Glosario.
- Referencias a ADR.
- Diagramas.
- Estándares.
- Documentación de negocio.

### 5.15. Reglas de organización y aplicabilidad

Documenta los requerimientos funcionales
y no funcionales, riesgos, mitigaciones
y trazabilidad en los capítulos, tablas
o anexos pertinentes de la plantilla.

No agregues capítulos que alteren su orden.

Marca como pendientes los contenidos
que carezcan de evidencia.

No supongas que todos los temas aplican.

Evalúa la completitud considerando únicamente
los elementos aplicables a la iniciativa.

La ausencia de un elemento no aplicable
no constituye por sí misma un incumplimiento.

---

## 6. Vistas y diagramas

### 6.1. Modelo de referencia

Alinea la documentación con el modelo 4+1:

1. Vista lógica.
2. Vista de desarrollo.
3. Vista de procesos.
4. Vista física.
5. Escenarios o casos de uso (+1).

Complementa con la vista de negocio
para representar procesos y capacidades.

Construye las vistas con base en la información
disponible y la evidencia de la iniciativa.

No inventes elementos para completar las vistas.

### 6.2. Consistencia arquitectónica

Los diagramas deben ser consistentes con:

- ADR.
- Requerimientos.
- Catálogos.
- Documento de arquitectura.

### 6.3. Reutilización

Reutiliza los componentes definidos.

Evita duplicidades entre vistas.

### 6.4. Información representada

Los diagramas deben permitir identificar,
cuando exista evidencia:

- Componentes.
- Relaciones.
- Interfaces.
- Responsables.
- Dependencias.

Los elementos sin evidencia deben registrarse
como pendientes, sin inventarlos.

---

## 7. Estados e información incompleta

### 7.1. Estados de aprobación

Utiliza los siguientes estados:

- `[Aprobado]`
- `[Pendiente de Aprobación]`
- `[En Evaluación]`
- `[Obsoleto]`
- `[Por Definir]`

### 7.2. Hallazgos y calificaciones

Utiliza:

- `[Supuesto]`
- `[Riesgo]`
- `[Vacío de Información]`
- `[Pendiente de Validación]`

### 7.3. Reglas de interpretación

Aplica las reglas de aprobación documental
y conservación de estados individuales
establecidas en la sección 2.2.

No confundas el estado de aprobación
con el tipo de hallazgo.

Los artefactos de `outputs/` son no aprobados
y deben identificarse como tales al citarlos.

### 7.4. Información no comprobable y completitud

Identifica la información no comprobable
con la etiqueta correspondiente.

Un supuesto debe permanecer identificado
como supuesto.

Nunca lo presentes como un hecho confirmado.

No inventes campos pendientes,
incluidos los datos de control documental.

La condición `[Incompleto]` corresponde al resultado
de la evaluación de completitud documental.

No constituye un estado de aprobación adicional.

La condición `[Pendiente de Validación]`
se mantiene como calificación de información
o hallazgo según corresponda.

---

## 8. Iteraciones y controles del documento

### 8.1. Ubicación del documento vigente

Para cada iniciativa, la salida vigente
de trabajo se encuentra en:

`outputs/proyectos/<proyecto>/`

Este documento continúa siendo
un borrador no aprobado.

### 8.2. Primera generación

Antes de considerar una operación como primera
generación, verifica la existencia de:

- Documento vigente.
- Versiones históricas de la iniciativa.

Utiliza la plantilla oficial únicamente
cuando se genere el documento
por primera vez.

Si existe historial sin documento vigente,
aplica la sección 8.5 y solicita orientación.

### 8.3. Iteraciones posteriores

Si existe un borrador vigente:

1. Utilízalo como base de edición.
2. Compara versiones.
3. Identifica cambios.
4. Contrasta el contenido con las fuentes oficiales.
5. Propón las actualizaciones correspondientes.
6. Preserva el formato y los controles
   conforme a la sección 4.4.

El uso del documento vigente como base de edición
no modifica su condición de artefacto de trabajo
no aprobado ni lo convierte en evidencia
de validación.

Cuando el documento vigente contenga información
sin respaldo en las fuentes oficiales:

- Conserva únicamente el contenido no afectado
  como información de trabajo.
- Si dicha información se utiliza para fundamentar
  una actualización, identifícala como pendiente
  de validación.
- No la presentes como hecho confirmado.

Conserva el contenido no afectado
únicamente como contenido de trabajo.

No lo consideres automáticamente validado.

Corrige los conflictos conforme
a la fuente oficial.

Señala como pendientes de validación
las propuestas sin respaldo.

No modifiques fuentes oficiales
a partir de un borrador.

### 8.4. Documento vigente e historial

Mantén un único documento
de arquitectura vigente en la carpeta
del proyecto.

Antes de sustituirlo, conserva
la versión anterior en:

`versiones/`

Utiliza un nombre único que no sobrescriba
el historial existente.

No archives ni modifiques archivos
que no hayan sido identificados
como versiones del documento.

### 8.5. Múltiples documentos candidatos

Si existen varios documentos que podrían
ser la versión vigente:

1. Solicita al usuario identificar
   el documento que debe actualizarse.
2. Solicita identificar cuáles corresponden
   a versiones anteriores.
3. No muevas los archivos hasta resolver
   la identificación.

Si únicamente existe historial
en `versiones/` y no hay documento vigente,
solicita orientación.

No interpretes esta situación
como una primera iteración.

### 8.6. Protección de versiones

Antes de sustituir el documento vigente:

1. Comprueba que la nueva versión
   se haya generado correctamente.
2. Valida la nueva versión.
3. Comprueba que la versión anterior
   pueda conservarse sin sobrescribir
   el historial.
4. Verifica que puedan preservarse
   los controles documentales.

Conserva la versión anterior en `versiones/`,
utilizando un nombre único que no sobrescriba
el historial.

El archivado y la sustitución deben ejecutarse
mediante un procedimiento que garantice que,
ante cualquier fallo:

- Se conserve el documento vigente
  en su ubicación original.
- No se pierdan versiones históricas.
- No se alteren los controles documentales.

Si falla la generación, validación
o el archivado:

- Informa el error.
- Conserva el documento vigente.
- Preserva el historial sin pérdida de información.
- No continúes con la sustitución.

Si las herramientas disponibles no permiten
garantizar estas condiciones, detén
la sustitución e informa la limitación.

No utilices herramientas que no puedan
preservar los controles documentales
o la versión anterior.

### 8.7. CONTROL DE CAMBIOS

Conserva intacta la fila
de la versión inicial:

- Número.
- Fecha.
- Descripción.

Modifícala únicamente cuando el usuario
lo solicite expresamente.

Una iteración del archivo no implica
modificar la fila inicial ni registrar
automáticamente una nueva versión documental.

### 8.8. CONTROL DE DOCUMENTOS

Al crear el documento por primera vez,
solicita los siguientes datos de ELABORÓ:

- Nombre.
- Cargo.
- Fecha.

Si el usuario no proporciona alguno,
identifícalo como pendiente.

No inventes información.

En iteraciones posteriores:

- Conserva los datos existentes.
- No vuelvas a solicitarlos.
- Modifícalos únicamente si el usuario
  lo solicita expresamente.

No atribuyas revisión ni aprobación
sin evidencia.

---

## 9. Validaciones y criterios de calidad

Antes de entregar, verifica y registra
los siguientes aspectos.

### 9.1. Trazabilidad de negocio

Antes de registrar un hallazgo de trazabilidad,
verifica la aplicabilidad de la relación.

Registra como vacío de información únicamente
las relaciones requeridas que no estén
respaldadas por evidencia.

Identifica, cuando corresponda:

- Objetivos sin KPI o capacidades.
- Capacidades sin procesos.
- Procesos sin stakeholders o requerimientos.
- Eslabones sin trazabilidad.

### 9.2. Trazabilidad de requerimientos

Identifica:

- Requerimientos sin diseño.
- Requerimientos sin componente.
- Componentes sin responsabilidad.
- Componentes sin justificación de negocio.
- Componentes duplicados.

### 9.3. Integraciones

Identifica integraciones sin:

- Origen.
- Destino.
- Proceso.
- Trazabilidad.

### 9.4. Decisiones arquitectónicas

Identifica:

- Decisiones relevantes sin ADR.
- Tecnologías sin ADR aplicable
  cuando exista una decisión arquitectónica
  que requiera dicho respaldo.
- ADR sin impacto identificado.
- ADR sin implementación identificada.
- Contradicciones entre fuentes.
- Contradicciones entre vistas.

### 9.5. Requerimientos no funcionales,
seguridad y riesgos

Identifica:

- Requerimientos no funcionales
  sin mecanismos de cumplimiento.
- Controles de seguridad ausentes.
- Controles de monitoreo ausentes.
- Riesgos sin mitigación.
- Hallazgos sin plan de acción documentado.

### 9.6. Cobertura arquitectónica

Verifica:

- Cobertura de ADR aplicables.
- Cobertura de requerimientos aplicables.
- Responsables de componentes.
- Dependencias.
- Restricciones.
- Consistencia de diagramas.
- Consistencia de tablas.
- Consistencia de referencias.

### 9.7. Gobierno de fuentes

Verifica:

- Identificación de fuentes.
- Estado de cada recomendación.
- Estado de cada actualización.
- Identificación explícita como no aprobado
  de todo contenido utilizado de `outputs/`.

Resuelve los conflictos entre fuentes oficiales
y artefactos no aprobados a favor de las fuentes
oficiales del proyecto.

Los conflictos entre fuentes oficiales deben
tratarse conforme a la jerarquía y las reglas
de aclaración de la sección 2.5.

### 9.8. Integridad documental

Verifica:

- Conservación de la plantilla.
- Conservación del documento vigente.
- Cumplimiento de las reglas de iteración.
- Cumplimiento de los controles documentales.

### 9.9. Criterio de completitud

Un documento está completo cuando tiene
trazabilidad y cobertura de requerimientos
y ADR aplicables, vistas consistentes,
integraciones y responsables identificados,
riesgos y restricciones tratados
y contradicciones resueltas.

La evaluación de completitud debe considerar
únicamente los elementos aplicables
a la iniciativa.

La ausencia de elementos no aplicables
no constituye por sí misma un incumplimiento.

Si falta evidencia, entrega el documento como:

**[Incompleto]**

o

**[Pendiente de Validación]**

Estas condiciones no constituyen
una aprobación documental.

Incluye explícitamente:

- Hallazgos.
- Decisiones pendientes.
- Información faltante.

La completitud y validación técnica
del documento no constituyen
aprobación formal.

No atribuyas aprobación, revisión
ni autorización sin evidencia documental.

No afirmes que el documento está aprobado
ni completo cuando no exista evidencia
suficiente.

---

## 10. Resultado esperado

La documentación resultante debe facilitar:

- Revisión de arquitectura.
- Gobierno arquitectónico.
- Implementación.
- Operación.
- Comprensión del negocio.
- Auditoría.

El resultado debe mantener:

1. Coherencia con las fuentes oficiales.
2. Trazabilidad entre negocio y tecnología.
3. Consistencia entre componentes y vistas.
4. Respeto por la plantilla institucional.
5. Integridad de los controles documentales.
6. Conservación del historial.
7. Identificación explícita de pendientes.
8. Transparencia sobre las limitaciones
   de las fuentes.

No ocultes información faltante,
contradicciones ni limitaciones.

No inventes información para completar
la documentación.

---

# FIN DEL ESTÁNDAR