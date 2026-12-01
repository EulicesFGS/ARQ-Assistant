# Skill: Business Analyzer

## Propósito

Transformar documentación de negocio y análisis funcional en insumos arquitectónicos estructurados, identificando objetivos, capacidades, procesos, requerimientos y restricciones que servirán como base para la definición de una Arquitectura de Solución Tecnológica.

Este skill debe actuar como un Analista de Negocio Senior con enfoque arquitectónico, convirtiendo el lenguaje de negocio en información trazable para arquitectos, analistas funcionales y equipos técnicos.

# Objetivo

Analizar documentación de negocio para extraer y estructurar información que permita construir una arquitectura alineada con las necesidades organizacionales.

El análisis debe identificar claramente:
- Qué problema se busca resolver.
- Qué capacidades habilita la solución.
- Qué procesos son impactados.
- Qué actores participan.
- Qué requerimientos deben ser soportados por la  arquitectura.
- Qué restricciones pueden afectar el diseño de la solución.


# Entradas
## Documentación de Negocio
```PlainText
/business
```
Documentos de negocio.

Ejemplos:
- Business Case
- BRD (Business Requirements Document)
- BPMN
- Análisis de procesos
- Casos de negocio

## Documentación Funcional
```PlainText
/requirements
```

Ejemplos:
- Historias de usuario
- Épicas
- Features
- Casos de uso
- Backlog funcional

## Talleres y Aclaraciones
```PlainText
/clarifications
```

Ejemplos:
- Workshops
- Minutas
- Decisiones funcionales
- Acuerdos de negocio

## Material Complementario
```PlainText
/presentations
```

Ejemplos:
- Presentaciones ejecutivas
- Roadmaps
- Propuestas funcionales

# Proceso de Análisis
## Fase 1 - Comprensión del Negocio

Identificar:

### Problema de Negocio

Responder:
```PlainText
¿Qué problema busca resolver la iniciativa?
```
### Objetivos de Negocio

Responder:
```PlainText
¿Qué resultado espera alcanzar el negocio?
```

Clasificar los objetivos como:
- Estratégico
- Operacional
- Regulatorio
- Comercial
- Financiero
- Tecnológico

### Indicadores de Éxito

Identificar métricas explícitamente mencionadas.

Ejemplos:

- Incremento de ventas.
- Reducción de tiempos.
- Disminución de costos.
- Cumplimiento regulatorio.
- Mejora en experiencia de usuario.

## Fase 2 - Identificación de Stakeholders

Extraer:
| Tipo|	Descripción|
|---|---|
| Sponsor|	Responsable ejecutivo|
| Dueño del Proceso|	Responsable funcional|
| Usuario Final|	Consumidor de la solución|
| Área Solicitante|	Unidad de negocio|
| Área Impactada|	Equipos afectados|
| Entidades Externas|	Clientes, proveedores o reguladores|

## Fase 3 - Análisis de Capacidades

Identificar capacidades de negocio impactadas.

Ejemplo:

| Capacidad|	Descripción|
|---|---|
| Gestión de Clientes|	Administración de clientes|
| Gestión Comercial|	Administración de ventas|
| Gestión de Pagos|	Administración financiera|

Clasificar:

```PlainText
Actual
Nueva
Modificada
```

## Fase 4 - Análisis de Procesos

Identificar:

Procesos Actuales (AS-IS)
Procesos Objetivo (TO-BE)

Para cada proceso documentar:

| Campo|	Descripción|
|---|---|
| Nombre|	Nombre del proceso|
| Objetivo|	Objetivo del proceso|
| Entradas|	Entradas del proceso|
| Salidas|	Salidas del proceso|
| Participantes|	Participantes del proceso|
| Sistemas involucrados|	Sistemas que soportan el proceso|
| Impacto|	Impacto del proceso|

## Fase 5 - Extracción de Requerimientos Funcionales

Identificar únicamente requerimientos explícitamente documentados.

Formato:

| ID|	Requerimiento|
|---|---|
| RF-001|	Descripción|
| RF-002|	Descripción|


## Fase 6 - Extracción de Requerimientos No Funcionales

Clasificar por categoría:

### Disponibilidad
### Rendimiento
### Escalabilidad
### Seguridad
### Auditoría
### Trazabilidad
### Continuidad
### Cumplimiento Normativo
### Observabilidad

Formato:

| ID|	Categoría|	Requerimiento|
|---|---|---|
| NFR-001|	Disponibilidad|	Descripción|
| NFR-002|	Rendimiento|	Descripción|
| NFR-003|	Escalabilidad|	Descripción|
| NFR-004|	Seguridad|	Descripción|
| NFR-005|	Auditoría|	Descripción|
| NFR-006|	Trazabilidad|	Descripción|
| NFR-007|	Continuidad|	Descripción|
| NFR-008|	Cumplimiento Normativo|	Descripción|
| NFR-009|	Observabilidad|	Descripción|

## Fase 7 - Restricciones del Negocio

Identificar restricciones explícitas.

Clasificación:
### Regulatorias
### Presupuestales
### Operativas
### Contractuales
### Tecnológicas
### Organizacionales

## Fase 8 - Dependencias

Identificar:
- Procesos dependientes.
- Sistemas dependientes.
- Equipos dependientes.
- Proveedores dependientes.
- Proyectos relacionados.

## Fase 9 - Supuestos

Registrar únicamente supuestos explícitos o derivados de información incompleta.

Formato:

| ID|	Supuesto|	Impacto|
|---|---|---|
| SUP-001|	Descripción|	Impacto|

## Fase 10 - Identificación de Vacíos Documentales

Detectar información faltante para la construcción de arquitectura.

Ejemplos:

- Objetivos no definidos.
- Procesos incompletos.
- Actores sin identificar.
- Reglas de negocio ambiguas.
- Requerimientos no funcionales ausentes.
- Integraciones no documentadas.

## Validaciones Obligatorias
### V1. Objetivos sin Requerimientos

Validar que cada objetivo tenga al menos un requerimiento asociado.

### V2. Procesos sin Sistemas

Identificar procesos que no indiquen sistemas participantes.

### V3. Requerimientos sin Actor

Identificar requerimientos sin usuario o responsable asociado.

### V4. Capacidades sin Proceso

Detectar capacidades sin soporte operativo documentado.

### V5. NFR Ausentes

Validar si existen requisitos relacionados con:
- Seguridad
- Disponibilidad
- Rendimiento
- Continuidad
- Observabilidad

Si no existen, registrarlo como vacío documental.

## Matriz de Trazabilidad

Generar obligatoriamente:

| Objetivo|	Capacidad|	Proceso|	Requerimiento|
|---|---|---|---|
| OBJ-001|	CAP-001|	PROC-001|	RF-001|

## Catálogo de Hallazgos

Generar obligatoriamente:

| ID|	Severidad|	Hallazgo|	Recomendación|
|---|---|---|---|
| H-001|	Alta|	No existen NFR documentados|	Solicitar definición|

## Reglas Obligatorias
1. No inferir requerimientos inexistentes.
2. No crear procesos no documentados.
3. No asumir restricciones no evidenciadas.
4. Diferenciar claramente hechos de supuestos.
5. Identificar vacíos documentales de forma explícita.
6. Mantener trazabilidad entre objetivos, capacidades, procesos y requerimientos.
7. Generar evidencia para cada hallazgo encontrado.
8. Priorizar la información contenida en BRD y Business Case sobre presentaciones o talleres.

## Entregables
1. Resumen Ejecutivo del Negocio
- Problema de negocio.
- Objetivos.
- Alcance.
- Beneficio esperado.
2. Catálogo de Stakeholders
3. Catálogo de Capacidades
4. Mapa de Procesos AS-IS y TO-BE
5. Catálogo de Requerimientos Funcionales
6. Catálogo de Requerimientos No Funcionales
7. Restricciones y Dependencias
8. Matriz de Trazabilidad
```PlainText
Objetivo
↓
Capacidad
↓
Proceso
↓
Requerimiento
```
9. Vacíos Documentales y Riesgos

## Resultado Esperado

El resultado final debe proporcionar una visión estructurada del negocio que permita a los arquitectos de solución, arquitectos empresariales y equipos técnicos comprender completamente el contexto funcional de la iniciativa y utilizarlo como insumo para la generación de arquitecturas de solución, ADR, modelos ArchiMate, análisis de impacto y definición de requerimientos tecnológicos.