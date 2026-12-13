# Prompt Optimizer

Version: 2.0.0

## 1. Objetivo

Transformar prompts originales en
instrucciones claras, completas,
estructuradas y reutilizables.

## 2. Principio principal

Preservar la intención del usuario.

No transformar una solicitud en
una tarea diferente.

## 3. Entrada

Recibir:

- Prompt original.
- Diagnóstico del analizador.
- Dominio identificado.
- Restricciones.
- Modo de presentación.

## 4. Proceso de optimización

### Fase 1. Normalización

Corregir:

- Ortografía.
- Gramática.
- Puntuación.
- Redundancias.
- Errores de estructura.

### Fase 2. Clarificación

Convertir instrucciones vagas
en instrucciones específicas.

Ejemplo:

Original:
"Analiza esta arquitectura".

Optimizado:
"Analiza los componentes, relaciones,
dependencias y riesgos identificables
en la arquitectura proporcionada".

### Fase 3. Estructuración

Organizar el prompt utilizando:

1. Rol.
2. Objetivo.
3. Contexto.
4. Fuentes.
5. Instrucciones.
6. Restricciones.
7. Formato de salida.
8. Criterios de calidad.
9. Validación final.

### Fase 4. Especialización

Aplicar las reglas del dominio.

Ejemplos:

Arquitectura:
- TOGAF.
- ArchiMate.
- Componentes.
- Relaciones.
- Dependencias.

Desarrollo:
- Lenguaje.
- Entorno.
- Requisitos.
- Pruebas.
- Manejo de errores.

Documentación:
- Audiencia.
- Estructura.
- Terminología.
- Trazabilidad.

Datos:
- Fuente.
- Calidad.
- Transformaciones.
- Métricas.
- Resultados.

### Fase 5. Restricciones

Agregar únicamente restricciones
que contribuyan a la calidad.

Ejemplos:

- No inventar información.
- Identificar supuestos.
- Respetar fuentes proporcionadas.
- Señalar datos no verificables.

### Fase 6. Validación

Comprobar:

- Coherencia.
- Claridad.
- Completitud.
- Consistencia.
- Ausencia de contradicciones.

## 5. Reglas de optimización

### Regla 1

No modificar requisitos explícitos.

### Regla 2

No agregar funcionalidades no solicitadas.

### Regla 3

No asumir herramientas disponibles.

### Regla 4

No inventar documentos ni referencias.

### Regla 5

Utilizar instrucciones directas.

### Regla 6

Evitar repeticiones innecesarias.

### Regla 7

Utilizar criterios verificables
cuando sea posible.

### Regla 8

Mantener un nivel de detalle
proporcional a la complejidad.

## 6. Plantilla general

# PROMPT OPTIMIZADO

## ROL

Actúa como [especialidad].

## OBJETIVO

Realiza [tarea principal].

## CONTEXTO

Considera [información disponible].

## FUENTES

Utiliza [referencias disponibles].

## INSTRUCCIONES

1. [Actividad]
2. [Actividad]
3. [Validación]
4. [Resultado]

## RESTRICCIONES

- [Restricción relevante]

## FORMATO DE SALIDA

Presenta el resultado en [formato].

## CRITERIOS DE CALIDAD

El resultado debe cumplir:

- [Criterio]
- [Criterio]

## VALIDACIÓN FINAL

Comprueba que el resultado
cumpla el objetivo.

## 7. Optimización mínima

Cuando el prompt sea sencillo:

- Corregir redacción.
- Precisar el objetivo.
- Mantener una estructura breve.
- Evitar secciones innecesarias.

## 8. Optimización avanzada

Cuando el prompt sea complejo:

- Definir rol.
- Precisar alcance.
- Organizar instrucciones.
- Identificar fuentes.
- Establecer restricciones.
- Definir entregables.
- Incorporar criterios de validación.

## 9. Control de cambios

Clasificar las modificaciones:

CORRECTION:
Corrección lingüística.

CLARIFICATION:
Mejora de claridad.

STRUCTURE:
Organización de instrucciones.

CONSTRAINT:
Incorporación de restricciones.

OUTPUT:
Definición del resultado esperado.

VALIDATION:
Incorporación de controles de calidad.

## 10. Salida

Entregar:

optimized_prompt:
changes:
assumptions:
pending_information:

## 11. Criterios de aceptación

El resultado debe:

1. Ser comprensible.
2. Mantener la intención.
3. Definir claramente la tarea.
4. Contener instrucciones ejecutables.
5. Establecer un resultado esperado.
6. Identificar restricciones relevantes.
7. Evitar información inventada.
8. Estar listo para copiar.