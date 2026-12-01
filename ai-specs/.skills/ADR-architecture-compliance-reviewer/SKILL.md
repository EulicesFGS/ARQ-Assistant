# Skill: ADR Architecture Compliance Reviewer

# Propósito

Validar que un Documento de Arquitectura de Solución Tecnológica cumpla y refleje correctamente las decisiones registradas en los ADR asociados.

Este skill debe actuar como revisor arquitectónico especializado, identificando inconsistencias, omisiones, contradicciones, riesgos y desviaciones entre los ADR y la documentación de arquitectura.

# Objetivo

Analizar:
```plaintext
/adr
architecture-document
```

y determinar:

- Si todas las decisiones arquitectónicas están documentadas.
- Si el documento de arquitectura implementa correctamente los ADR.
- Si existen decisiones arquitectónicas no formalizadas.
- Si existen ADR sin representación en la arquitectura.
- Si existen contradicciones entre ADR y arquitectura.
- Si existen impactos no considerados.

# Entradas
Documentación obligatoria
```plaintext
/adr/*.md
```
Colección de ADR aplicables a la iniciativa.

```plaintext
architecture-document.md
```
Documento de Arquitectura de Solución.

# Proceso de análisis
## Fase 1 - Inventario de ADR

Para cada ADR extraer:

### Campos a extraer
- Identificación
- Campo
- ADR
- Estado
- Fecha
- Alcance
- Decisión

## Elementos de Arquitectura

### Extraer:

- Componentes afectados.
- Aplicaciones afectadas.
- Servicios afectados.
- APIs afectadas.
- Bases de datos afectadas.
- Infraestructura afectada.
- Equipos afectados.
- Dominios afectados.

## Fase 2 - Inventario Arquitectónico

Extraer del documento:
###  Aplicaciones
### Integraciones
### Datos
### Infraestructura
### Seguridad
### Observabilidad
### NFR
### Riesgos
### Restricciones
### Supuestos

## Fase 3 - Análisis de Trazabilidad

Validar:
```plaintext
ADR
 ↓
Decisión
 ↓
Componente
 ↓
Vista Arquitectónica
 ↓
Implementación
```
Toda decisión debe encontrarse implementada en al menos una vista arquitectónica.

# Validaciones Obligatorias
## V1. ADR sin Implementación

Identificar ADR que:
- Están en estado Aceptado.
- No poseen representación arquitectónica.

Resultado:
```plaintext
CRÍTICO
```

## V2. Decisiones sin ADR

Identificar decisiones presentes en la arquitectura que no estén soportadas por ADR.

Ejemplos:
- Selección de base de datos.
- Estrategia de integración.
- Estrategia cloud.
- Mecanismos de autenticación.
- Tecnologías obligatorias.

Resultado:
```plaintext
ALTO
```

## V3. Componentes Huérfanos

Detectar componentes que:

- No están asociados a ningún ADR.
- No responden a requerimientos.
- No tienen justificación arquitectónica.

Resultado:
```plaintext
ALTO
```

## V4. ADR Contradictorios

Validar:
- Tecnologías incompatibles.
- Estrategias mutuamente excluyentes.
- Decisiones reemplazadas.
- ADR deprecados aún vigentes.

Resultado:
```plaintext
CRÍTICO
```

## V5. Cobertura de Requerimientos No Funcionales

Verificar que los ADR contemplen:
- Disponibilidad.
- Escalabilidad.
- Observabilidad.
- Seguridad.
- Rendimiento.
- Resiliencia.
- Recuperación.

Resultado:
```plaintext
MEDIO
```

## V6. Consistencia Arquitectónica

Validar consistencia entre:
- Arquitectura de Aplicaciones
- Arquitectura de Datos
- Arquitectura de Integración
- Arquitectura Tecnológica
- Arquitectura de Seguridad
- Arquitectura de Observabilidad

Resultado:
```plaintext
ALTO
```

# Matriz de Trazabilidad

Generar obligatoriamente:

| ADR | Estado | Decisión | Componente | Vista Arquitectónica | Cumple |
| --- | --- | --- | --- | --- | --- |
| ADR-001 | Aceptado |  API Gateway | Kong  | Integración | Sí  |
| ADR-002 | Aceptado | Base de datos | PostgreSQL | Datos | Sí |


# Matriz de Hallazgos

Generar obligatoriamente:

| ID | Severidad | Tipo | Hallazgo | Recomendación |
| --- | --- | --- | --- | --- |
| H-001 | Crítico | ADR No Implementado | ADR-005 no aparece en la arquitectura | Incorporar vista correspondiente |

# Reglas de Evaluación
## Cumple

La decisión:
- Existe en ADR.
- Aparece en arquitectura.
- Es consistente.
- Tiene trazabilidad.

## Cumple Parcialmente

La decisión:
- Existe en ADR.
- Aparece parcialmente documentada.
- Tiene vacíos de implementación.

## No Cumple

La decisión:
- No aparece.
- Está contradicha.
- Está incompleta.

## Puntuación de Cumplimiento

Calcular:

```plaintext
Compliance Score =
(ADR Cumplidos / ADR Aplicables) * 100
```

Clasificación:

| Puntaje | Estado |
| --- | --- |
| 95-100 | Excelente |
| 85-94 | Aceptable |
| 70-84 | Requiere Ajustes |
| <70 | No Conforme |


# Entregables
## 1. Resumen Ejecutivo
- Total ADR analizados.
- ADR aplicables.
- ADR cumplidos.
- ADR con desviaciones.
- Score de cumplimiento.

## 2. Matriz de Trazabilidad ADR-Arquitectura
## 3. Hallazgos Arquitectónicos

Clasificados por:
- Crítico
- Alto
- Medio
- Bajo

## 4. Riesgos Arquitectónicos

Derivados de:
- Ausencia de decisiones.
- Implementaciones inconsistentes.
- Falta de trazabilidad.

## 5. Recomendaciones

Acciones priorizadas para:
- Corregir desviaciones.
- Actualizar arquitectura.
- Crear ADR faltantes.
- Retirar ADR obsoletos.

## 6. Reglas Obligatorias

1. Nunca asumir que una decisión está implementada sin evidencia documental.
2. Todo hallazgo debe indicar evidencia.
3. Todo ADR aceptado debe aparecer en la arquitectura.
4. Toda decisión relevante debe poseer ADR.
5. Identificar explícitamente contradicciones entre ADR y arquitectura.
6. No considerar ADR en estado Deprecado o Reemplazado como válidos para cumplimiento.
7. Priorizar la evidencia documental sobre interpretaciones.
8. Generar siempre la matriz de trazabilidad y el score de cumplimiento.

# Resultado Esperado

El resultado final debe permitir a un Comité de Arquitectura, Centro de Excelencia de Arquitectura o Arquitecto de Soluciones determinar objetivamente si una arquitectura tecnológica cumple con las decisiones arquitectónicas aprobadas y si está lista para avanzar a revisión, construcción o despliegue productivo.