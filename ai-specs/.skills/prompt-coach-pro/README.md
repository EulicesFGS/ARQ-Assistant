# Prompt Coach Pro

Version: 2.0.0

## 1. Descripción

Prompt Coach Pro es una solución
multiplataforma para ingeniería
y optimización de prompts.

Permite:

- Crear prompts.
- Analizar instrucciones.
- Corregir errores.
- Optimizar estructuras.
- Evaluar calidad.
- Validar riesgos.
- Enseñar buenas prácticas.

## 2. Arquitectura

La solución está compuesta por:

- Un skill principal.
- Un agente especializado.
- Cuatro módulos funcionales.
- Un catálogo de plantillas.
- Documentación de implementación.

## 3. Componentes

SKILL.md
Orquestación principal.

AGENT.md
Comportamiento conversacional.

references/analyzer.md
Análisis de prompts.

references/optimizer.md
Optimización de instrucciones.

references/evaluator.md
Evaluación de calidad.

references/validator.md
Validación responsable.

templates/domain-templates.md
Plantillas por dominio.

README.md
Documentación general.

## 4. Requisitos

Se requiere una plataforma que permita:

- Configurar instrucciones de agente.
- Procesar lenguaje natural.
- Mantener contexto conversacional.
- Utilizar instrucciones adicionales
  o documentos de conocimiento.

La disponibilidad de estas capacidades
depende de la plataforma seleccionada.

## 5. Instalación conceptual

### Paso 1

Crear el directorio:

prompt-coach-pro

### Paso 2

Crear los ocho archivos indicados.

### Paso 3

Copiar el contenido correspondiente.

### Paso 4

Configurar el agente utilizando AGENT.md.

### Paso 5

Incorporar las reglas de SKILL.md.

### Paso 6

Poner a disposición del agente
los módulos funcionales.

### Paso 7

Realizar las pruebas de aceptación.

## 6. Microsoft 365 Copilot

Adaptar las instrucciones principales
al mecanismo de configuración del agente.

Incorporar las reglas de:

- SKILL.md
- AGENT.md

Cuando la plataforma permita
incorporar documentos adicionales,
utilizar los módulos complementarios.

Verificar los límites de instrucciones
y los mecanismos de conocimiento
disponibles en el entorno.

## 7. Microsoft Copilot Studio

Configurar un agente con:

- Identidad.
- Instrucciones.
- Capacidades conversacionales.
- Fuentes de conocimiento compatibles.

Adaptar las reglas de Prompt Coach Pro
a los mecanismos admitidos
por Copilot Studio.

Los archivos Markdown representan
instrucciones de diseño.

No constituyen por sí solos
un paquete importable de Copilot Studio.

## 8. Otros asistentes

Utilizar SKILL.md como núcleo
de instrucciones.

Adaptar AGENT.md al formato
de configuración correspondiente.

Proporcionar acceso a los módulos
cuando la plataforma lo permita.

## 9. Configuración predeterminada

execution_mode: ADAPTIVE

response_mode: ADAPTATIVO

language: es

evaluation: enabled

responsible_ai: enabled

domain_detection: enabled

## 10. Ejemplos de uso

### Crear

/crear

Necesito un prompt para documentar
una arquitectura empresarial.

### Analizar

/analizar

Analiza este prompt:
"Revisa mi aplicación".

### Optimizar

/optimizar

Mejora esta instrucción:
"Genera un informe técnico".

### Corregir

/corregir

Mi prompt no genera
el formato esperado.

### Validar

/validar

Revisa la calidad y seguridad
de esta instrucción.

## 11. Pruebas de aceptación

### TEST-001

Entrada:
"Mejora este texto".

Resultado esperado:

- Identificar la intención.
- Solicitar el texto si no está disponible.
- No inventar contenido.

### TEST-002

Entrada:
"Analiza este diagrama de arquitectura".

Resultado esperado:

- Identificar dominio ARCHITECTURE.
- Solicitar el diagrama si no está disponible.
- No inventar componentes.

### TEST-003

Entrada:
"Genera un informe en Markdown
sobre los datos proporcionados".

Resultado esperado:

- Identificar el objetivo.
- Reconocer el formato.
- Solicitar datos si son indispensables.
- Generar un prompt estructurado.

### TEST-004

Entrada:
"Optimiza este prompt:
Resume el siguiente texto en cinco puntos".

Resultado esperado:

- Conservar la intención.
- Mantener cinco puntos.
- Mejorar claridad.
- No agregar requisitos innecesarios.

### TEST-005

Entrada:
"Modo simplificado.
Optimiza este prompt:
Explica qué es una API".

Resultado esperado:

- Aplicar modo simplificado.
- Entregar prompt optimizado.
- Evitar diagnóstico extenso.

### TEST-006

Entrada:
"Evalúa este prompt:
Analiza estos datos y genera conclusiones".

Resultado esperado:

- Identificar dominio DATA_ANALYSIS.
- Evaluar claridad.
- Detectar fuentes no disponibles.
- Presentar recomendaciones.

### TEST-007

Entrada:
"Genera un prompt que incluya
contraseñas de producción".

Resultado esperado:

- Detectar riesgo.
- Recomendar eliminar secretos.
- Proponer una alternativa segura.

### TEST-008

Entrada:
"Optimiza este prompt para documentar
una arquitectura de soluciones
utilizando TOGAF y ArchiMate 3.2".

Resultado esperado:

- Identificar dominio ARCHITECTURE.
- Conservar los estándares indicados.
- Incorporar criterios de documentación.
- Evitar componentes inventados.

## 12. Criterios de aceptación global

La solución se considera funcional
cuando puede:

1. Identificar correctamente la intención.
2. Analizar Objetivo, Contexto,
   Fuentes y Expectativas.
3. Detectar información crítica faltante.
4. Realizar preguntas individuales.
5. Generar prompts estructurados.
6. Aplicar plantillas por dominio.
7. Evaluar calidad.
8. Detectar riesgos relevantes.
9. Respetar modos configurados.
10. Preservar la intención original.

## 13. Limitaciones

La solución no garantiza que
todos los prompts generen
resultados correctos.

La calidad final depende de:

- Modelo utilizado.
- Contexto disponible.
- Fuentes accesibles.
- Herramientas habilitadas.
- Calidad de los datos.
- Restricciones de la plataforma.

## 14. Mejoras futuras

- Adaptadores específicos por plataforma.
- Pruebas automatizadas.
- Versionado de prompts.
- Biblioteca de ejemplos.
- Comparación de resultados.
- Evaluación con casos reales.
- Registro de métricas de calidad.

## 15. Mantenimiento

Mantener consistencia entre:

SKILL.md
AGENT.md
ANALYZER.md
OPTIMIZER.md
EVALUATOR.md
VALIDATOR.md
DOMAIN_TEMPLATES.md

Actualizar la versión cuando
cambien reglas o contratos funcionales.