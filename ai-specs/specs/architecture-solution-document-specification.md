---
nombre: architecture-business-driven-document-specification
description: Estándar corporativo para la generación, validación y mantenimiento de documentos de Arquitectura de Soluciones Tecnológicas.
alwaysApply: true
---

# Arquitectura de Soluciones - Estándar de Generación Documental

## Propósito

Este documento define las reglas, metodología, estructura, validaciones y criterios obligatorios para generar documentación de Arquitectura de Soluciones Tecnológicas.

Su objetivo es garantizar que toda arquitectura generada mantenga:

- Trazabilidad con el negocio.
- Consistencia arquitectónica.
- Alineación con ADR.
- Cumplimiento de estándares corporativos.
- Calidad documental.
- Reutilización del conocimiento.

## 1. Principios Fundamentales

### Arquitectura impulsada por el negocio

Toda arquitectura debe explicar primero:

1. El problema de negocio.
2. La capacidad habilitada.
3. El proceso impactado.
4. La solución tecnológica.

Nunca iniciar una descripción desde la tecnología.

### Trazabilidad Obligatoria

Objetivo de Negocio
↓
Capacidad
↓
Proceso
↓
Requerimiento
↓
ADR
↓
Componente
↓
Vista Arquitectónica

Todo elemento sin trazabilidad debe registrarse como hallazgo.

### Evidencia antes que Inferencia

La documentación debe basarse exclusivamente en evidencia encontrada en ADR, requerimientos, BRD, Business Case, workshops, diagramas y catálogos autorizados.

No se permite inventar:

- Requerimientos
- Integraciones
- Componentes
- Riesgos
- Dependencias
- Restricciones

Toda información no comprobable debe marcarse como [Supuesto].

### Consistencia Arquitectónica

Las vistas arquitectónicas deben representar la misma solución.

### Iteraciones y controles del documento

Para cada iniciativa, la salida vigente se encuentra en
`outputs/proyectos/<proyecto>/`. Usa la plantilla oficial únicamente cuando se
genera el documento por primera vez; si ya existe un documento de arquitectura
vigente, úsalo como base y actualiza sus secciones sin perder contenido no
afectado, formato, tablas ni controles.

- Mantén un único documento de arquitectura vigente en la carpeta del proyecto.
  Antes de sustituirlo, conserva la versión anterior en la subcarpeta `versiones/`,
  con un nombre único que no sobrescriba el historial. No archives ni modifiques
  otros archivos que no se hayan identificado como versiones de ese documento.
- Si existen varios documentos que podrían ser la versión vigente, solicita al
  usuario que identifique cuál actualizar y cuáles son versiones anteriores antes
  de moverlos. Si solo existe historial en `versiones/` y no hay documento
  vigente, solicita orientación; no lo trates como una primera iteración.
- Genera y valida la nueva versión antes de reemplazar la vigente. Si falla la
  generación, la validación o el archivado, informa el error y conserva el
  documento vigente y el historial sin pérdida de información.
- En **CONTROL DE CAMBIOS**, conserva intacta la fila de la versión inicial,
  incluidos su número, fecha y descripción, salvo que el usuario solicite
  expresamente modificarla. Una iteración del archivo no implica cambiar esa
  fila ni registrar automáticamente una nueva versión documental.
- En **CONTROL DE DOCUMENTOS**, pregunta al usuario por nombre, cargo y fecha
  de **ELABORÓ** únicamente al crear el documento por primera vez. Si no
  proporciona algún dato, identifícalo como pendiente, sin inventarlo. En
  iteraciones posteriores conserva los datos existentes y no los vuelvas a
  solicitar, salvo que el usuario pida expresamente modificarlos. No atribuyas
  revisión ni aprobación sin evidencia.

## 2. Jerarquía de Información

### Prioridad 1
- ADR aprobados
- Arquitecturas vigentes
- Diagramas oficiales
- Documentación corporativa aprobada

### Prioridad 2
- Requerimientos
- Historias de Usuario
- BRD
- Business Case

### Prioridad 3
- Workshops
- Clarificaciones
- Presentaciones ejecutivas

### Prioridad 4
- Repositorios
- Configuraciones
- Código fuente
- Fuentes MCP

## 3. Metodología de Análisis

### Fase 1. Entendimiento del Negocio
- Problema de negocio
- Objetivos
- Procesos
- Capacidades
- Stakeholders

### Fase 2. Análisis Funcional
- Casos de uso
- Reglas de negocio
- Historias
- Restricciones operativas
- Eventos

### Fase 3. Análisis de Datos
- Entidades
- Maestros
- Datos transaccionales
- Productores
- Consumidores

### Fase 4. Análisis Tecnológico
- Aplicaciones
- Servicios
- APIs
- Integraciones
- Bases de datos
- Infraestructura

### Fase 5. Análisis de Riesgos
- Dependencias críticas
- Riesgos operativos
- Riesgos tecnológicos
- Riesgos de seguridad
- Riesgos de continuidad

## 4. Estructura Obligatoria del Documento

1. Resumen Ejecutivo
2. Contexto de Negocio
3. Alcance Arquitectónico
4. Fuera de Alcance
5. Requerimientos Funcionales
6. Requerimientos No Funcionales
7. Restricciones y Supuestos
8. Decisiones Arquitectónicas
9. Arquitectura AS-IS
10. Arquitectura TO-BE
11. Arquitectura de Aplicaciones
12. Arquitectura de Integración
13. Arquitectura de Datos
14. Arquitectura Tecnológica
15. Arquitectura de Seguridad
16. Observabilidad
17. Riesgos
18. Estrategia de Implementación
19. Referencias

## 5. Reglas de Redacción

Utilizar:
- Usa voz activa, frases directar y terminología técnica precisa sin relleno.
- Separa hechos confirmados de supuestos o elementos por definir (marca estos elementos como [POR DEFINIR])
- No inventes metricas, versiones, puertos ni servicios que no esten en el cotexto
- Evitar lenguaje especulativo.

## 6. Modelo de Vistas

Basado en 4+1:
- Vista de Negocio
- Vista Lógica
- Vista de Desarrollo
- Vista de Procesos
- Vista Física
- Vista +1

## 7. Validaciones Obligatorias

- Objetivo → Capacidad
- Capacidad → Proceso
- Proceso → Requerimiento
- Requerimiento → ADR
- ADR → Componente

Validar consistencia, riesgos, dependencias y cobertura de ADR.

## 8. Criterios de Calidad

Un documento se considera completo cuando:

- Todos los ADR aplicables están reflejados.
- Todos los requisitos poseen implementación arquitectónica.
- Todas las vistas son consistentes.
- Existe trazabilidad completa.
- Riesgos, restricciones y supuestos están identificados.

## Resultado Esperado

El documento resultante debe permitir que arquitectos, desarrolladores, operaciones, auditores y líderes de negocio comprendan la solución sin requerir contexto adicional.
