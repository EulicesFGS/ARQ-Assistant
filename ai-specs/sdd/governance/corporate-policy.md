# Política corporativa base para SDD

## Alcance y estado

Este archivo propone los controles mínimos para la versión draft `1.0.0` del
publicador local en `ai-specs/sdd/registry.json`. No representa políticas de una organización externa
que no hayan sido proporcionadas y aprobadas. Antes de declarar cumplimiento
corporativo, el responsable de gobierno debe confirmar y registrar las políticas
aplicables, sus dueños y su versión.

## Controles obligatorios

1. Mantener las fuentes editables dentro de `ai-specs/`; los archivos de herramienta
   son proyecciones generadas o referencias delgadas.
2. No añadir secretos ni datos sensibles a specs, prompts, ejemplos, commits,
   pruebas o registros de ejecución.
3. Fijar la versión de la base corporativa; no consumir ramas o etiquetas flotantes.
4. No permitir que una regla de proyecto rebaje una política corporativa.
5. Requerir aprobación humana para constitución, ambigüedades materiales, diseño,
   plan de implementación, excepciones de seguridad y aceptación de salida.
6. Preservar evidencia y trazabilidad desde requisitos hasta pruebas y resultados.
7. No sobrescribir ni eliminar automáticamente artefactos existentes durante
   inicialización, migración o regeneración de adaptadores.
8. Dar a los agentes el mínimo contexto y permisos necesarios; no preaprobar shell,
   escritura amplia ni herramientas privilegiadas.
9. Informar limitaciones de validación y controles externos no ejecutados.
10. Registrar origen, versión y huella de cada adaptador generado.

## Excepciones

Una excepción debe incluir identificador, política afectada, motivo, alcance,
riesgo, mitigación, aprobador y vencimiento. No se aceptan excepciones a la
prohibición de incluir credenciales o secretos. Los validadores notifican
excepciones vencidas o incompletas como error.

## Versionado

Una nueva publicación requiere revisión de cambios, schemas válidos, validación
reproducible y actualización explícita de versión. Las releases publicadas no se
modifican. El registro debe incluir estado aprobado, aprobador y evidencia de la
revisión de políticas; los proyectos consumidores actualizan su pin mediante un
cambio revisable.
