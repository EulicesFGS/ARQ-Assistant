# Arquitectura SDD corporativa y multiherramienta

## 1. Propósito y límites

Esta arquitectura establece `ai-specs/` como única fuente editable de constituciones,
especificaciones, agentes, skills, comandos, workflows y políticas de gobierno. Los
archivos que una herramienta exige fuera de esa raíz son proyecciones generadas,
identificables y comprobables; nunca se editan como fuentes maestras.

El diseño cubre proyectos nuevos y repositorios existentes. No presupone que una
herramienta puede cargar cualquier ruta ni que los formatos de agentes, skills y
comandos sean intercambiables. Las capacidades de integración se fijan en
[`registry.json`](./registry.json) junto con sus referencias oficiales.

## 2. Modelo conceptual y límites de confianza

```text
Publicador corporativo (release inmutable)
                  │ versión fijada; nunca una rama flotante
                  ▼
ai-specs/governance/ ── políticas, precedencia, seguridad y schemas
                  │
                  ├── ai-specs/specs/          especificaciones y constituciones
                  ├── ai-specs/.agents/        contratos y perfiles canónicos
                  ├── ai-specs/.skills/        skills canónicas reutilizables
                  ├── ai-specs/.commands/      comandos canónicos
                  ├── ai-specs/sdd/workflows/  transiciones ejecutables
                  └── ai-specs/.changes/       artefactos de cambio y trazabilidad
                              │
                    adaptador determinista
                              ▼
          Copilot / Claude Code / Cursor y herramientas futuras
```

`ai-specs/sdd/registry.json` declara el publicador Git y los directorios
canónicos. La versión `1.0.0` está en estado `draft` y puede distribuirse
técnicamente desde un commit exacto sin aprobación corporativa formal. La
distribución técnica no publica la política, no cambia el estado del registro y no
certifica gobernanza. Para una publicación corporativa, el publicador debe pasar
a `published` únicamente después de registrar la revisión aprobada, su responsable
y evidencia formal.

Los consumidores pueden fijar una versión SemVer o, preferentemente, el SHA
completo del commit que contiene la fuente. `scripts/sdd.py distribute` instala
una instantánea de `ai-specs/` desde ese objeto Git; no copia las definiciones a
una segunda ubicación dentro del proyecto. En el repositorio consumidor, esa
instantánea es la única raíz canónica local; las extensiones y requisitos propios
del proyecto se mantienen en el overlay definido por `registry.json`. La
herramienta solo añade archivos ausentes o idénticos: ante cualquier colisión de
contenido no escribe ningún archivo. Los cambios posteriores requieren revisión
y reconciliación explícitas.

Los proyectos consumidores fijan la versión corporativa y mantienen sus
requisitos, decisiones y contexto en su overlay local. Un overlay solo puede
añadir detalle o endurecer un control. No puede debilitar una regla corporativa
ni sustituirla silenciosamente. Un conflicto requiere una decisión humana
registrada. La versión de la política corporativa y su aprobación siguen siendo
pendientes hasta que exista evidencia oficial; una instantánea técnica no las
inventa ni las satisface.

Los cambios a definiciones canónicas se revisan como código. Una release es
inmutable; el consumidor actualiza su versión explícitamente y conserva la
precedencia indicada aquí. Los artefactos generados registran la ruta de fuente,
versión y SHA-256 del texto UTF-8 con finales de línea normalizados a LF para
hacer auditable su procedencia entre plataformas. La distribución informa además
el SHA completo del commit consumido.

## 3. Precedencia y herencia

Aplicar en orden:

1. Políticas corporativas obligatorias y controles de seguridad.
2. Especificaciones y decisiones aprobadas del proyecto.
3. Requisitos de la iniciativa y clarificaciones aceptadas.
4. Plan y tareas aprobados para el cambio.
5. Código y pruebas como resultado verificable.
6. Adaptadores de herramienta como proyecciones de los anteriores.

Una capa inferior puede especializar una superior si no la contradice. En conflicto,
prevalece la regla más restrictiva y el cambio queda bloqueado hasta resolver la
contradicción. No se resuelven diferencias por orden accidental de carga de archivos.

## 4. Artefactos y contratos

| Componente | Contrato mínimo | Dueño | Control |
| --- | --- | --- | --- |
| Constitution | Principios, límites, gobierno, seguridad y aceptación | Arquitectura + gobierno | Aprobación humana, versionado |
| Specification | Requisitos `REQ-*`, escenarios y criterios medibles | Requisitos / negocio | Completitud y trazabilidad |
| Clarification | Pregunta, opciones, respuesta, responsable y fecha | Dueño del requisito | No iniciar plan con ambigüedad bloqueante |
| Plan | Alternativas, decisiones, componentes, riesgos y estrategia de prueba | Arquitectura | Aprobación antes de tareas |
| Tasks | IDs `TASK-*`, dependencias, requisito origen y prueba asociada | Planificación | Grafo acíclico y cobertura |
| Implementación | Cambios acotados que referencian tareas y requisitos | Ingeniería | Revisión y checks |
| Validación | Resultado, comando, evidencia, brechas y decisión de salida | QA / validador | No declarar éxito con controles pendientes |
| Agent | Rol, entradas, salidas, límites y criterios de parada | Arquitectura SDD | Schema y referencias |
| Skill | Propósito, entradas, salidas, dependencias y validaciones | Responsable de capacidad | `SKILL.md` y enlaces válidos |
| Command | Etapa, argumentos, artefactos, skill y control de transición | Mantenedor SDD | Reproducible, sin secretos |
| Workflow | Estado inicial, transiciones permitidas, gates y evidencias | Gobierno | Validación estructural y de trazabilidad |

Cada artefacto tiene un identificador estable, origen, estado y enlaces a los
artefactos que lo preceden. No se usan nombres de archivo como IDs de requisito.

## 5. Ciclo de vida y control de transiciones

El orden verificable se define en [`workflows/lifecycle.json`](./workflows/lifecycle.json).
Constitution establece reglas; Specify registra el qué/por qué; Clarify resuelve
ambigüedades; Plan define cómo; Tasks descompone el plan; Implement ejecuta tareas
aprobadas; Validate contrasta los resultados contra criterios y evidencia.

La transición se bloquea si faltan artefactos, responsables, criterios de aceptación
o trazabilidad. Clarify puede concluir sin cambios solo si cada ambigüedad material
queda explícitamente resuelta o marcada como no bloqueante con dueño y fecha.
Implement no se habilita sin aprobación del plan y las tareas. Validate puede
devolver el cambio a Specify, Plan, Tasks o Implement; no modifica silenciosamente
los artefactos que evalúa.

## 6. Agentes, skills y comandos

Los agentes son perfiles con una responsabilidad acotada: arquitectura,
requisitos, planificación, implementación, pruebas y validación. Los skills son
procedimientos reutilizables con contrato explícito y carga progresiva. Los
comandos invocan una etapa y su skill; no redefinen reglas ni mantienen copias de
prompts. El workflow autoriza o deniega transiciones y conserva evidencias.

Los agentes no pueden aprobar sus propios gates, inventar políticas corporativas,
solicitar ni imprimir secretos, ni afirmar validaciones no ejecutadas. Las salidas
son propuestas hasta la aprobación indicada en el workflow.

## 7. Adaptadores multiherramienta

Se prefieren referencias directas cuando el formato/herramienta las documenta. Para
contenido que debe descubrirse en una ruta nativa, se generan proyecciones desde
`ai-specs/`; la sincronización es determinista y comprueba deriva. Un archivo generado
no se edita manualmente. Si ya existe un archivo manual en la ruta destino, la
generación falla con conflicto y lo preserva.

La implementación inicial usa Agent Skills en `.agents/skills/` para Copilot y
Cursor, según las ubicaciones publicadas por ambas herramientas; genera la
proyección equivalente en `.claude/skills/`. Copilot recibe agentes y prompts
generados en `.github/agents/` y `.github/prompts/`; Claude Code recibe agentes
proyectados en `.claude/agents/` y comandos de etapa como skills invocables. Cursor
consume skills y las instrucciones de `AGENTS.md`; no se generan formatos de agentes
Cursor no confirmados en su contrato oficial. No se sobrescriben los puntos de
entrada del repositorio durante esta migración.

Si una versión de herramienta cambia sus ubicaciones o su formato, se actualiza la
matriz de compatibilidad y su prueba antes de activar la proyección. Herramientas
futuras se integran mediante un adaptador registrado; no se cambia la semántica
canónica.

## 8. Trazabilidad

Cada cambio conserva relaciones verificables:

```text
REQ-* → SPEC-* / escenario → ADR-* (cuando aplique)
     → TASK-* → archivo(s) de implementación → TEST-* → resultado Validate
```

Los requisitos pueden declararse como no implementables para un cambio solo con
justificación revisada. Todo test debe apuntar al requisito o riesgo que verifica.
Los IDs son únicos en el espacio del cambio; los enlaces deben resolver dentro del
workspace y no pueden escapar de él.

## 9. Seguridad, políticas y secretos

- No almacenar credenciales, tokens, claves privadas ni valores secretos en
  especificaciones, logs, ejemplos, adaptadores o tests.
- Referenciar nombres de variables de entorno o gestores de secretos; usar valores
  ficticios no operables en ejemplos.
- Las herramientas reciben solo los archivos/contextos necesarios y respetan la
  autorización de la persona usuaria.
- Ninguna skill incluye herramientas privilegiadas preaprobadas por defecto.
- El detector de secretos es heurístico y complementa, no reemplaza, los controles
  corporativos aprobados y los escáneres de secretos del repositorio.
- Las políticas organizacionales no presentes en el repositorio se registran como
  dependencia pendiente; no se inventan ni se consideran cumplidas.

## 10. Inicialización y migración

`distribute --ref <SHA> --target <proyecto>` lee un commit o tag SemVer exacto del
checkout Git de origen y agrega `ai-specs/` al proyecto consumidor. Comprueba el
registro contra su esquema, limita tamaño y cantidad de archivos, rechaza
symlinks, contenido no UTF-8 y patrones de secretos, y preflighta todos los
destinos antes de escribir. Conserva los archivos idénticos y falla sin cambios
si encuentra una colisión; nunca cambia `releaseStatus` ni los datos de
`policyReview`. El comando requiere Git y que el checkout de origen y el proyecto
consumidor estén en directorios separados.

`init` copia las plantillas del proyecto desde el checkout de distribución; se
puede ejecutar después de `distribute`. La repetición es no destructiva y falla
ante colisiones. `migrate` primero
diagnostica convenciones y archivos existentes, produce un informe y propone
adopciones; no mueve, elimina ni reemplaza material durante el diagnóstico. La
aplicación requiere un manifiesto con aprobación humana, hash SHA-256 por fuente,
rutas explícitas y acción `copy`; preflighta todos los elementos antes de escribir.
Solo copia a namespaces canónicos permitidos, nunca modifica ni elimina originales
y rechaza secretos, cambios de hash y colisiones. Las ambigüedades quedan para
resolución humana.

Los adaptadores se regeneran solo después de validar el catálogo. Las operaciones
de inicialización, migración y sincronización aceptan modo de verificación sin
escrituras y se pueden ejecutar en CI.

## 11. Validación y aceptación

El validador comprueba estructura, schemas, enlaces internos, IDs y trazabilidad,
transiciones del workflow, presencia y hash de adaptadores, referencias oficiales
de capacidades y patrones de secretos. Un chequeo estático no demuestra la
corrección semántica de requisitos ni la seguridad de una arquitectura; esos
controles requieren revisión humana y controles corporativos externos.

La solución se considera conforme cuando:

1. `ai-specs/` contiene toda fuente editable y cada proyección indica su origen.
2. El overlay del proyecto no puede debilitar controles corporativos.
3. Cada etapa tiene entradas, salidas, responsable, controles y aceptación.
4. Los agentes, skills, comandos y workflow pasan sus schemas y enlaces.
5. Cada requisito tiene cobertura de plan/tarea/prueba o una excepción aprobada.
6. Los adaptadores se regeneran de forma reproducible y el chequeo de deriva pasa.
7. El escaneo no encuentra secretos conocidos ni accesos fuera del workspace.
8. La migración no destruye ni sobrescribe archivos existentes.
9. Las limitaciones del entorno y las políticas externas pendientes se reportan,
   nunca se presentan como validaciones exitosas.
