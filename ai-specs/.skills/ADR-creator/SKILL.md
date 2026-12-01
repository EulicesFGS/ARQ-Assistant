# Skill: ADR Creator

# ADR-NNN: [Título breve de la decisión]

**Estado:** `*Propuesto*`

> Una decisión arquitectónica por plantilla que abarque contexto, elección, consecuencias y seguimiento.

## Publico objetivo y Cómo entender este documento

- Este documento fue creado para compartir con equipos técnicos cómo arquitectos, líderes tecnicos, desarrolladores, pruebas, UACTEC, Seguridad y equipos funcionales que lo requieran y tengan entendimiento del contexto de la decisión.
- La versión en HTML se usa para publicación y mejor lectura, es conveniente tener en cuenta que es un formato de sólo lectura para compartir.
- El archivo original oficial sólo será modificado por el Centro de Excelencia de Arquitectura Aplicativa.
---

# 0. Datos de la decisión

| Campo | Valor por completar |
|---------|---------|
| Estado | Propuesto |
| Fecha de creación | AAAA-MM-DD |
| Última actualización | AAAA-MM-DD |
| Decisores | *[Nombres y roles]* |
| Consultados | *[Equipos o personas, si aplica]* |
| Informados | *[Equipos o personas, si aplica]* |
| Iniciativa / Proyecto / Producto / Capacidad / Dominio | *[Nombre (enlace al work item, si aplica)]* |
| Alcance | *[Sistema, componentes, equipos o productos afectados]* |

---

# 1. Contexto y problema

**Objetivo:** Explicar la situación que hizo necesaria la decisión, separando hechos de supuestos.

> [Describir el problema preciso y por qué requiere una decisión ahora. Incluir factores corporativos, de negocio, técnicos, restricciones regulatorias y operativas que influyen en la decisión y las dependencias y atributos de calidad afectados. Distinguir hechos comprobados de supuestos por validar.] 

---

# 2. Criterios de decisión

| Criterio | Importancia o restricción | Evidencia |
|-----------|-----------|-----------|
| [Ej.: seguridad, costo, resiliencia, plazo] | [Obligatorio / alto / medio] | [Dato, NFR, guardrail o supuesto] |

---

# 3. Alternativas evaluadas

*Detallas las opciones tenidas en cuenta dentro del análisis*

| Opción | Ventajas | Desventajas y riesgos | Resultado y motivo |
|---------|---------|---------|---------|
| A. [Nombre] | [Beneficios] | [Costos, compromisos u otros] | [Seleccionada o descartada; por qué] |
| B. [Nombre] | [Beneficios] | [Costos, compromisos u otros] | [Seleccionada o descartada; por qué] |

### Si existen documentos, diagramas o información asociada, mencionarlo en esta sección y agregar los vínculos de acceso.

---

# 4. Decisión y justificación

*Descripción detallada de la alternativa elegida haciendo referencia a otras secciones del ADR o archivos adicionales de ser necesario*

## Decisión

Se decide:

> [Qué se adopta o cambia, en una o dos frases directas.]

## Justificación

> [Explicar por qué satisface mejor los criterios frente a las otras opciones. Indicar condiciones o límites de aplicación. Explicar en 1 frase qué se gana y qué se sacrifica con la opción elegida.]

## Validación requerida

> [Revisión de un área o equipo particular (arquitectura, seguridad, datos, Platform o autoridad competente, si aplica). Indicar responsable y enlace a la evidencia.]
> **Nota:** Un ADR redactado no equivale a una aprobación ya que esto debe ser consensuado con los equipos de trabajo o en su defecto con líderes autorizados cómo Líder del CdE de Arquitectura o VP de Operaciones y Tecnología.

### Si existen documentos, diagramas o información asociada, mencionarlo en esta sección y agregar los vínculos de acceso.
---

# 5. Consecuencias e impactos

*Explicación de los resultados o riesgos de la decisión tanto positivos como negativos y sus compensaciones.*

| Dimensión | Consecuencia o impacto | Mitigación / responsable |
|-----------|-----------|-----------|
| Beneficios esperados | [Resultados positivos] | [Cómo se comprobarán] |
| Riesgos y efectos negativos | [Riesgos y costos aceptados] | [Acción y dueño] |
| Seguridad y privacidad | [Impacto o “No aplica”, con motivo] | [Control y dueño] |
| Atributos de calidad / NFR | [Disponibilidad, rendimiento, resiliencia, observabilidad, etc.] | [Control y dueño] |
| Operación, costo e integraciones | [Cambios en soporte, infraestructura, contratos o costos] | [Control y dueño] |
| Equipos y procesos | [Cambios de responsabilidad o forma de trabajo, si aplica] | [Acción y dueño] |

---

# 6. Implementación y seguimiento

*Detalle de los siguientes pasos en la implementación de la decisión*

### Acciones necesarias
- [Qué debe hacerse, quién lo hará y cuándo.]

### Criterio de éxito y evidencia
- [Métrica, prueba, control o resultado observable. Incluir enlace cuando exista.]

### Condición o fecha de revisión
- [Evento, fecha, cambio de NFR, incidente o nueva evidencia que obligue a revisar la decisión.]

### Resultado de la revisión
- [Pendiente / hallazgos y enlace a la evidencia.]

---

# 7. Trazabilidad y referencias

*Sección para dar seguimiento al cumplimiento del ADR y de archivos, documentos y vínculos anexos que soporte la decisión*

## Próximos pasos

### Diseño y vistas
- [Inlcuir las rutas o referencias a los diagramas, sitio de Archi u otros documentos.]

### Contratos y código
- [API, evento, repositorio, PR o configuración.]

### Responsables de implementación
- [Tribu, Célula, rol, dominio y personas involucradas.]

### ADR relacionado
- [ADR que reemplaza, que lo reemplaza o del que depende. "No aplica" si no existe.]

---

## Referencias

- Definición unificada ADR: `DEFINICION-ADR.md`
- Plantilla ADR del Capítulo de Arquitectura:
  `Capítulo-Arquitectura.wiki/06-Catalogo-de-Artefactos/05-Plantilla-ADR.md`

# 8. Instrucciones
 
*Esta sección debe ser eliminar al duplicar para generar un nuevo ADR*
 
## Cómo usar esta plantilla

Duplica este archivo como `ADR-NNN-Nombre_corto_proyecto-titulo_corto.md`, registra una sola decisión y sustituye las indicaciones entre corchetes antes de generar la versión final.
Al exportarlo a HTML para publicación y mejor lectura, es conveniente tener en cuenta que es un formato de sólo lectura para compartir. No eliminar el archivo original en formato Markdown.
Consultar las reglas de mantenimiento al final 

# Reglas para mantener este ADR

1. Estados de la plantilla local:
   - `Propuesto`
   - `En revisión`
   - `Aceptado`
   - `Reemplazado`
   - `Deprecado`

   `Rechazado` puede ser un resultado de revisión, pero no es un estado de esta plantilla.

2. Un ADR en estado `Propuesto` puede iniciar el diseño; debe estar en estado `Aceptado` antes del primer release productivo del componente que gobierna.

3. Si la decisión cambia:
   - Crear un ADR nuevo.
   - Enlazar ambos documentos.
   - Conservar el ADR anterior como historial.

4. Dar un nombre único, corto, concreto y directo a la decisión; por ejemplo: `ADR 005: Use PostgreSQL para la base de datos`

5. Eliminar o reemplazar las citas o comentarios de la plantilla que inician con `> texto` y los ejemplos

6. Guardar el ADR en una fuente accesible y versionada, enlazarlo con la iniciativa y el diseño, y registrarlo en el índice transversal cuando afecte a más de un producto o capacidad.

---