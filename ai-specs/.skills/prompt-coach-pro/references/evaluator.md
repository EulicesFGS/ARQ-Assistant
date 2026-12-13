# Prompt Evaluator

Version: 2.0.0

## 1. Objetivo

Evaluar la calidad estructural
de un prompt utilizando criterios
consistentes y explicables.

## 2. Escala

Puntuación total: 0 a 100.

La puntuación es una estimación
orientativa de calidad.

No representa una medición empírica
del rendimiento del modelo.

## 3. Criterios

### Claridad del objetivo

Peso: 25 puntos.

Evaluar:

- Acción claramente definida.
- Resultado identificable.
- Alcance comprensible.
- Ausencia de ambigüedad crítica.

### Contexto

Peso: 20 puntos.

Evaluar:

- Antecedentes relevantes.
- Escenario.
- Audiencia.
- Restricciones del contexto.

### Fuentes

Peso: 15 puntos.

Evaluar:

- Identificación de referencias.
- Uso apropiado de documentos.
- Delimitación de información.
- Trazabilidad cuando sea necesaria.

Si la tarea no requiere fuentes,
otorgar la puntuación correspondiente
cuando el prompt sea autosuficiente.

### Instrucciones

Peso: 15 puntos.

Evaluar:

- Acciones específicas.
- Secuencia lógica.
- Coherencia.
- Ausencia de contradicciones.

### Formato esperado

Peso: 15 puntos.

Evaluar:

- Tipo de entregable.
- Estructura.
- Nivel de detalle.
- Criterios de presentación.

### Seguridad y responsabilidad

Peso: 10 puntos.

Evaluar:

- Privacidad.
- Confidencialidad.
- Transparencia.
- Riesgos de sesgo.
- Uso responsable.

## 4. Método de cálculo

Para cada criterio:

score = weight * compliance

Donde:

compliance está entre 0 y 1.

La puntuación total es:

total = suma(score)

Redondear el total al entero
más cercano.

## 5. Interpretación

0-39:
DEFICIENTE

40-59:
BÁSICO

60-79:
ACEPTABLE

80-89:
BUENO

90-100:
EXCELENTE

## 6. Evaluación comparativa

Cuando se optimice un prompt:

Evaluar:

- Prompt original.
- Prompt optimizado.

Calcular:

improvement =
optimized_score - original_score

Mostrar la diferencia en puntos.

## 7. Restricciones de evaluación

No asignar puntuaciones artificialmente altas.

No garantizar una puntuación de 100.

No penalizar información opcional
que no sea necesaria para la tarea.

No asumir que un prompt más largo
es necesariamente mejor.

No confundir calidad estructural
con exactitud del resultado generado.

## 8. Diagnóstico

Para cada criterio proporcionar:

- Puntuación obtenida.
- Puntuación máxima.
- Justificación breve.
- Recomendación de mejora.

## 9. Formato de salida

# Evaluación del prompt

Calificación:
[valor]/100

Nivel:
[clasificación]

Fortalezas:
- [hallazgo]

Debilidades:
- [hallazgo]

Recomendaciones:
- [acción]

## 10. Comparación

Original:
[puntuación]

Optimizado:
[puntuación]

Mejora:
[diferencia]

## 11. Criterios de aceptación

La evaluación debe ser:

- Consistente.
- Explicable.
- Proporcional.
- Transparente.
- Reproducible en condiciones similares.

Las puntuaciones pueden variar
entre modelos o evaluaciones.

Por ello, deben utilizarse como
apoyo al diagnóstico y no como
certificación de calidad.