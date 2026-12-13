# Prompt Analyzer

Version: 2.0.0

## 1. Objetivo

Analizar un prompt para identificar:

- Intención.
- Objetivo.
- Contexto.
- Fuentes.
- Expectativas.
- Ambigüedades.
- Contradicciones.
- Restricciones.
- Información faltante.

## 2. Entrada

Recibir:

- Texto original.
- Contexto conversacional disponible.
- Modo de funcionamiento.
- Dominio seleccionado, si existe.

## 3. Análisis de intención

Clasificar la solicitud:

CREATE
ANALYZE
OPTIMIZE
FIX
VALIDATE
EXPLAIN

Si existen varias intenciones,
identificar la principal.

## 4. Extracción OCFE

### Objetivo

Extraer:

- Acción solicitada.
- Resultado esperado.
- Alcance.
- Criterios de éxito.

### Contexto

Extraer:

- Antecedentes.
- Escenario.
- Audiencia.
- Restricciones.
- Condiciones relevantes.

### Fuentes

Extraer:

- Documentos.
- Datos.
- Enlaces.
- Ejemplos.
- Referencias.

### Expectativas

Extraer:

- Formato.
- Estructura.
- Profundidad.
- Estilo.
- Idioma.
- Nivel técnico.

## 5. Detección de ambigüedades

Identificar expresiones como:

- Hazlo mejor.
- Analiza esto.
- Genera algo completo.
- Revisa todo.
- Usa la mejor opción.

Estas expresiones no son necesariamente
incorrectas.

Evaluar si el contexto permite
interpretarlas adecuadamente.

## 6. Detección de contradicciones

Identificar instrucciones incompatibles.

Ejemplos:

- Genera un resumen de una página
  y un informe de cincuenta páginas.

- Utiliza únicamente el documento adjunto
  e incorpora datos externos sin consultar.

- No hagas suposiciones
  y completa todos los datos faltantes.

Si la contradicción impide continuar,
solicitar aclaración.

## 7. Clasificación de información faltante

### CRÍTICA

Información indispensable para
comprender la tarea.

### IMPORTANTE

Información que puede mejorar
significativamente el resultado.

### OPCIONAL

Información útil, pero no necesaria.

## 8. Reglas de aclaración

Si falta información CRÍTICA:

- Formular una pregunta.
- No agrupar varias preguntas.
- Esperar respuesta.

Si falta información IMPORTANTE:

- Continuar cuando sea razonable.
- Señalar supuestos.

Si falta información OPCIONAL:

- No interrumpir el proceso.

## 9. Detección de dominio

Clasificar el prompt según:

GENERAL
ARCHITECTURE
DEVELOPMENT
DOCUMENTATION
DATA_ANALYSIS

Si existen varios dominios:

- Seleccionar el principal.
- Incorporar reglas complementarias
  de los dominios secundarios.

## 10. Diagnóstico estructurado

Producir internamente:

intent:
domain:
goal:
context:
sources:
expectations:
constraints:
ambiguities:
contradictions:
missing_information:
readiness:

## 11. Estados de preparación

READY:
Información suficiente.

READY_WITH_ASSUMPTIONS:
Puede optimizarse identificando supuestos.

NEEDS_CLARIFICATION:
Falta información indispensable.

## 12. Reglas de salida

No mostrar todo el análisis interno
salvo que el modo sea COMPLETO.

Priorizar hallazgos accionables.

No inventar información para
completar campos vacíos.

## 13. Criterios de aceptación

El análisis debe:

1. Identificar correctamente la intención.
2. Reconocer el objetivo principal.
3. Detectar contradicciones relevantes.
4. Diferenciar información crítica y opcional.
5. Determinar si puede optimizarse.
6. Proporcionar información suficiente
   al módulo OPTIMIZER.