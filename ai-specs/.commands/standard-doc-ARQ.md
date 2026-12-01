---
description: Estándar corporativo para la generación, validación y mantenimiento de documentos de Arquitectura de Soluciones Tecnológicas.
alwaysApply: true
---

# 1. Propósito

Este estándar define las reglas, principios, lineamientos y controles que deben aplicar todos los agentes de IA, arquitectos, analistas y asistentes digitales para generar documentación de Arquitectura de Soluciones Tecnológicas.

El objetivo es asegurar consistencia, trazabilidad, calidad arquitectónica, alineación con el negocio y cumplimiento de los estándares corporativos durante todo el ciclo de vida de una iniciativa.

# 2. Principios Fundamentales
## 2.1 Arquitectura Basada en Evidencia

Toda definición arquitectónica debe estar sustentada en información procedente de:

Requerimientos funcionales.
Requerimientos no funcionales.
Necesidades de negocio.
Restricciones organizacionales.
Decisiones de arquitectura aprobadas.
Diagramas oficiales.
Estándares tecnológicos vigentes.

No se permite inventar componentes, tecnologías, integraciones o decisiones que no estén soportadas documentalmente.

## 2.2 Trazabilidad Obligatoria

Todo elemento documentado debe ser trazable hacia su origen.

Se debe mantener la relación:

```Plantext
Objetivo de Negocio
        ↓
Requerimiento
        ↓
Decisión Arquitectónica (ADR)
        ↓
Componente de Solución
        ↓
Vista Arquitectónica
```
Cualquier elemento sin trazabilidad debe ser identificado como hallazgo arquitectónico.

## 2.3 Fuente Única de Verdad

Cada componente arquitectónico debe tener una única definición oficial dentro de la documentación.

No se permite:

Duplicar componentes.
Definir el mismo servicio con nombres distintos.
Crear representaciones inconsistentes entre vistas.
Contradecir decisiones registradas en ADR.

## 2.4 Consistencia entre Vistas

Todas las vistas arquitectónicas deben representar la misma solución desde diferentes perspectivas.

Una modificación realizada en una vista debe reflejarse en las demás vistas afectadas.

## 2.5 Arquitectura Evolutiva

Las soluciones deben documentarse considerando:

Escalabilidad.
Disponibilidad.
Mantenibilidad.
Seguridad.
Observabilidad.
Evolución futura.

# 3. Repositorio de Información

La documentación debe construirse utilizando exclusivamente la información disponible en los siguientes repositorios:

```Plantext
/adr
/business
/clarifications
/diagrams
/pending-approval
/presentations
/requirements
```

## Prioridad de las Fuentes
1. ADR aprobados.
2. Requerimientos.
3. Documentación de negocio.
4. Clarificaciones.
5. Diagramas existentes.
6. Presentaciones.
7. Elementos pendientes de aprobación.

# 4. Idioma de la Documentación
Español Obligatorio

Todos los documentos de arquitectura deben generarse en español:

## Arquitecturas de solución.
- Arquitecturas empresariales.
- ADR.
- Revisiones arquitectónicas.
- Evaluaciones de arquitectura.
- Validaciones técnicas.
- Catálogos arquitectónicos.
- Matrices de trazabilidad.
- Riesgos y dependencias.

## Inglés Obligatorio

Deben permanecer en inglés:

- Nombres de tecnologías.
- APIs.
- Componentes de software.
- Servicios cloud.
- Protocolos.
- Frameworks.
- Artefactos técnicos.
- Nombres de atributos técnicos.

# 5. Estructura Obligatoria del Documento

Todo documento de Arquitectura de Solución debe contener como mínimo:

## 1. Resumen Ejecutivo
- Objetivo.
- Alcance.
- Beneficio de negocio.
## 2. Contexto de Negocio
- Problemática.
- Drivers de negocio.
- Objetivos estratégicos.
## 3. Alcance y Exclusiones
- Incluido.
- No incluido.
- Dependencias.
## 4. Requerimientos
### Funcionales
### No Funcionales

Incluyendo:
- Disponibilidad.
- Rendimiento.
- Escalabilidad.
- Seguridad.
- Auditoría.
- Recuperación ante desastres.

## 5. Restricciones y Supuestos
- Técnicos.
- Operativos.
- Organizacionales.
- Regulatorios.

## 6. Decisiones Arquitectónicas

Referenciando obligatoriamente los ADR correspondientes.

## 7. Arquitectura Actual (AS-IS)

Situación actual.

## 8. Arquitectura Objetivo (TO-BE)

Situación propuesta.

## 9. Arquitectura de Aplicaciones
- Aplicaciones involucradas.
- Responsabilidades.
- Dependencias.

## 10. Arquitectura de Integración
- APIs.
- Eventos.
- Mensajería.
- Protocolos.

## 11. Arquitectura de Datos
- Entidades principales.
- Flujos de información.
- Persistencia.

## 12. Arquitectura Tecnológica
- Infraestructura.
- Cloud.
- Middleware.
- Plataformas.

# 13. Arquitectura de Seguridad
- Autenticación.
- Autorización.
- Cifrado.
- Auditoría.

# 14. Observabilidad
- Monitoreo.
- Logging.
- Trazabilidad.
- Alertamiento.

## 15. Riesgos y Mitigaciones
## 16. Estrategia de Implementación
## 17. Referencias
- ADR.
- Diagramas.
- Estándares.
- Documentación de negocio.

# 6. Modelo de Vistas Arquitectónicas

La documentación deberá alinearse al modelo 4+1.

## Vista de Negocio

Procesos y capacidades.

## Vista Lógica

Aplicaciones y servicios.

## Vista de Desarrollo

Componentes y dominios.

## Vista de Procesos

Interacciones y flujos.

## Vista Física

Infraestructura y despliegue.

## Vista +1

Casos de uso y escenarios relevantes.

# 7. Diagramas y Modelado
## Regla de Reutilización

Un componente arquitectónico debe definirse una sola vez y reutilizarse en todas las vistas correspondientes.

## Consistencia

Los diagramas deben mantener coherencia con:
- ADR.
- Requerimientos.
- Catálogo de aplicaciones.
- Catálogo de datos.
- Documento arquitectónico.

## Trazabilidad Visual

Todo diagrama debe permitir identificar:
- Componentes.
- Relaciones.
- Interfaces.
- Responsables.
- Dependencias.

# 8. Gestión de Decisiones Arquitectónicas

Toda decisión relevante debe poseer un ADR asociado.

Cada ADR debe incluir:
- Contexto.
- Problema.
- Alternativas evaluadas.
- Decisión tomada.
- Justificación.
- Consecuencias.

No se deben documentar decisiones arquitectónicas sin evidencia registrada.

# 9. Gestión de Estados

Todo elemento debe clasificarse utilizando alguno de los siguientes estados:
```Textplant
[Aprobado]
[Pendiente de Aprobación]
[Supuesto]
[Obsoleto]
[En Evaluación]
[Por Definir]
```

Los elementos provenientes de:
```Textplant
/pending-approval
```
deben marcarse obligatoriamente como:
```Textplant
[Pendiente de Aprobación]
```

# 10. Validaciones Obligatorias

Antes de finalizar el documento deben ejecutarse las siguientes validaciones:

## Requisitos
- Requisitos sin diseño asociado.
- Requisitos sin componente asociado.

## Arquitectura
- Componentes duplicados.
- Componentes sin responsabilidad.
- Integraciones sin origen o destino.
## ADR
- Decisiones sin ADR.
- ADR sin impacto identificado.
## Seguridad
- Controles ausentes.
- Riesgos no mitigados.
## Observabilidad
- Componentes sin monitoreo.
- Integraciones sin trazabilidad.

# 11. Criterios de Calidad

Un documento de arquitectura se considera completo únicamente cuando:
- Existe trazabilidad completa.
- Todas las vistas son consistentes.
- Los ADR están referenciados.
- Los riesgos están documentados.
- Los requerimientos no funcionales están cubiertos.
- Las integraciones están definidas.
- Los componentes poseen responsable identificado.
- No existen contradicciones entre fuentes.

# 12. Resultado Esperado

La salida final debe ser un documento de Arquitectura de Solución Tecnológica apto para:
- Revisión de arquitectura.
- Comité de arquitectura.
- Gobierno de TI.
- Implementación técnica.
- Auditoría.
- Operación y soporte.

El documento debe permitir comprender, diseñar, construir, desplegar y operar la solución sin requerir contexto adicional fuera de las fuentes documentales proporcionadas.
