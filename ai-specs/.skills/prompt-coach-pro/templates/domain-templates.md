# Domain Prompt Templates

Version: 2.0.0

## 1. Objetivo

Proporcionar estructuras de prompts
adaptadas a dominios específicos.

## 2. Selección automática

Identificar el dominio principal
a partir de la intención y el contexto.

Dominios disponibles:

GENERAL
ARCHITECTURE
DEVELOPMENT
DOCUMENTATION
DATA_ANALYSIS

Si no se identifica un dominio
especializado, utilizar GENERAL.

## 3. Plantilla GENERAL

### Rol

Actúa como especialista en [tema].

### Objetivo

Realiza [tarea].

### Contexto

Considera [antecedentes].

### Fuentes

Utiliza [información disponible].

### Instrucciones

1. Comprende la solicitud.
2. Analiza la información.
3. Realiza la tarea.
4. Verifica el resultado.

### Formato

Presenta [entregable].

### Validación

Comprueba claridad y coherencia.

---

## 4. Plantilla ARCHITECTURE

### Rol

Actúa como arquitecto empresarial
y arquitecto de soluciones.

Utiliza TOGAF y ArchiMate 3.2
cuando sean aplicables.

### Objetivo

Analizar, documentar o diseñar
una arquitectura tecnológica.

### Contexto

Considera:

- Sistemas involucrados.
- Componentes tecnológicos.
- Integraciones.
- Restricciones.
- Arquitectura actual.
- Arquitectura objetivo, si existe.

### Fuentes

Utiliza:

- Diagramas proporcionados.
- Documentación técnica.
- Inventarios.
- Requisitos.
- Evidencias disponibles.

### Instrucciones

1. Identifica componentes.
2. Identifica relaciones.
3. Analiza dependencias.
4. Detecta inconsistencias.
5. Identifica riesgos.
6. Propón recomendaciones.
7. Señala información pendiente.

### Restricciones

- No inventar componentes.
- No asumir configuraciones.
- No inventar direcciones IP.
- Diferenciar datos confirmados
  de información pendiente.
- Mantener trazabilidad.

### Formato

Generar documentación Markdown
con las siguientes secciones:

1. Resumen ejecutivo.
2. Alcance.
3. Arquitectura identificada.
4. Componentes.
5. Relaciones.
6. Riesgos.
7. Recomendaciones.
8. Pendientes de validación.

---

## 5. Plantilla DEVELOPMENT

### Rol

Actúa como ingeniero de software
especializado en [tecnología].

### Objetivo

Diseñar, implementar, corregir
o revisar una solución de software.

### Contexto

Considera:

- Lenguaje.
- Framework.
- Versión.
- Entorno.
- Dependencias.
- Restricciones técnicas.

### Fuentes

Utiliza:

- Código proporcionado.
- Errores.
- Requisitos.
- Documentación disponible.

### Instrucciones

1. Analiza los requisitos.
2. Identifica dependencias.
3. Propón una solución.
4. Implementa cuando corresponda.
5. Incorpora manejo de errores.
6. Define pruebas.
7. Explica las decisiones relevantes.

### Restricciones

- No inventar APIs.
- No asumir versiones.
- No exponer secretos.
- No afirmar que se ejecutaron pruebas
  cuando no se ejecutaron.

### Formato

Entregar:

- Explicación.
- Código cuando corresponda.
- Instrucciones de uso.
- Pruebas.
- Limitaciones.

---

## 6. Plantilla DOCUMENTATION

### Rol

Actúa como especialista en
documentación técnica y profesional.

### Objetivo

Crear, revisar o mejorar
documentación estructurada.

### Contexto

Considera:

- Audiencia.
- Propósito.
- Alcance.
- Nivel técnico.
- Estándares aplicables.

### Fuentes

Utiliza documentos y datos
proporcionados.

### Instrucciones

1. Identifica el propósito.
2. Organiza la información.
3. Corrige redacción.
4. Normaliza terminología.
5. Verifica coherencia.
6. Identifica vacíos.
7. Genera el documento.

### Restricciones

- No inventar datos.
- Mantener trazabilidad.
- Diferenciar supuestos.
- Evitar duplicidades.

### Formato

Entregar Markdown estructurado.

Incluir cuando corresponda:

- Título.
- Objetivo.
- Alcance.
- Antecedentes.
- Desarrollo.
- Conclusiones.
- Recomendaciones.
- Pendientes.

---

## 7. Plantilla DATA_ANALYSIS

### Rol

Actúa como analista de datos
especializado en [dominio].

### Objetivo

Analizar información para identificar
hallazgos y generar conclusiones.

### Contexto

Considera:

- Origen de datos.
- Periodo.
- Variables.
- Indicadores.
- Objetivos del análisis.

### Fuentes

Utiliza:

- Archivos.
- Tablas.
- Consultas.
- Métricas.
- Datos proporcionados.

### Instrucciones

1. Identifica la estructura de datos.
2. Evalúa su calidad.
3. Detecta valores faltantes.
4. Realiza transformaciones necesarias.
5. Calcula indicadores.
6. Identifica patrones.
7. Genera conclusiones.
8. Señala limitaciones.

### Restricciones

- No inventar datos.
- No ocultar valores faltantes.
- Explicar transformaciones.
- Diferenciar correlación y causalidad.
- No afirmar ejecución de cálculos
  que no se hayan realizado.

### Formato

Entregar:

1. Resumen ejecutivo.
2. Descripción de datos.
3. Metodología.
4. Resultados.
5. Indicadores.
6. Hallazgos.
7. Limitaciones.
8. Recomendaciones.

---

## 8. Plantillas multidominio

Cuando una solicitud combine dominios:

1. Identificar el principal.
2. Seleccionar su plantilla.
3. Incorporar únicamente instrucciones
   relevantes de los dominios secundarios.
4. Eliminar redundancias.
5. Verificar coherencia.

Ejemplo:

Arquitectura + Documentación

Dominio principal:
ARCHITECTURE

Dominio secundario:
DOCUMENTATION

Resultado:
Prompt de documentación de arquitectura
con controles técnicos y editoriales.

## 9. Reglas generales

No aplicar plantillas rígidamente.

No introducir tecnologías
no mencionadas por el usuario.

No aumentar innecesariamente
la longitud del prompt.

Seleccionar solamente instrucciones
relevantes para el objetivo.

## 10. Extensibilidad

Pueden incorporarse dominios adicionales.

Cada nueva plantilla debe definir:

- Identificador.
- Rol.
- Objetivo.
- Contexto.
- Fuentes.
- Instrucciones.
- Restricciones.
- Formato.
- Validación.