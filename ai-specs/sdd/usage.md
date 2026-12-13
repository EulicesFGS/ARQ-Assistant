# Uso del toolkit SDD

Las herramientas usan Python 3.11 o posterior y solo la biblioteca estándar para
validación, inicialización, inventario de migración y sincronización.

Desde la raíz del repositorio:

```powershell
python .\scripts\sdd.py distribute --root C:\tools\ARQ-Assistant --ref <40-character-commit-sha> --target C:\work\new-project
python .\scripts\sdd.py init --target C:\work\new-project
python .\scripts\sdd.py sync-adapters --root C:\work\new-project --write
python .\scripts\sdd.py validate --root C:\work\new-project --structural-only
python .\scripts\sdd.py validate
python .\scripts\sdd.py validate --structural-only
python .\scripts\sdd.py sync-adapters --write
python .\scripts\sdd.py sync-adapters --check
python .\scripts\sdd.py init --target C:\work\new-project
python .\scripts\sdd.py migrate --root C:\work\existing-project
python .\scripts\sdd.py migrate --root C:\work\existing-project --write-inventory
python .\scripts\sdd.py migrate --root C:\work\existing-project --apply-manifest C:\work\existing-project\ai-specs\sdd\migrations\approved.json
python -m unittest discover -s .\src\tests\mcp_architect -p test_sdd_tooling.py
```

## Distribución técnica desde un borrador

La distribución técnica puede consumir una versión `draft`; no exige aprobación
corporativa y no altera `publisher.releaseStatus` ni `publisher.policyReview`.
Clona el repositorio de distribución fuera del proyecto consumidor, fija el
checkout a una versión o commit concreto y pasa el SHA completo al comando:

```powershell
git clone https://github.com/EulicesFGS/ARQ-Assistant.git C:\tools\ARQ-Assistant
git -C C:\tools\ARQ-Assistant checkout --detach <40-character-commit-sha>
python C:\tools\ARQ-Assistant\scripts\sdd.py distribute --root C:\tools\ARQ-Assistant --ref <40-character-commit-sha> --target C:\work\new-project
python C:\tools\ARQ-Assistant\scripts\sdd.py init --target C:\work\new-project
$project = "C:\work\new-project"
$source = "C:\tools\ARQ-Assistant"
foreach ($name in @("AGENTS.md", "CLAUDE.md")) {
    $destination = Join-Path $project $name
    if (-not (Test-Path $destination)) {
        Copy-Item (Join-Path $source $name) $destination
    }
}
python C:\tools\ARQ-Assistant\scripts\sdd.py sync-adapters --root C:\work\new-project --write
python C:\tools\ARQ-Assistant\scripts\sdd.py validate --root C:\work\new-project --structural-only
```

Las instrucciones de entrada son referencias delgadas, no definiciones maestras.
Si el proyecto ya tiene `AGENTS.md` o `CLAUDE.md`, no las reemplaces: intégrales
una referencia a `ai-specs/` y verifica después que los enlaces directos funcionen.

El comando acepta un SHA completo o una etiqueta SemVer (`1.2.3` o `v1.2.3`);
una etiqueta debe coincidir con `publisher.version`. Informa el commit SHA
resuelto para registrar la procedencia exacta. Para reproducibilidad, fija ese
SHA en el procedimiento de bootstrap del consumidor y consérvalo en su control
de versiones. No se debe consumir una rama flotante.

`distribute` instala solo archivos canónicos de `ai-specs/`; no sobrescribe
archivos existentes. Los idénticos se preservan y cualquier colisión de
contenido cancela la operación antes de escribir. En un repositorio existente,
ejecuta primero `migrate --root <proyecto>` para inventariar su estado. Si la
distribución detecta definiciones distintas, reconcilia el diff explícitamente;
el instalador no resuelve ni elimina contenido del proyecto. Después, ejecuta
`init` para añadir las plantillas de overlay que falten y sincroniza los
adaptadores.

La distribución técnica no equivale a una publicación corporativa.
`validate --structural-only` comprueba la estructura sin certificar gobernanza.
`validate` continúa bloqueando hasta que la publicación tenga estado `published`
y exista revisión de política aprobada con responsable y evidencia formal.

`sync-adapters --write` solo crea o actualiza archivos que ya estén marcados como
generados. Si encuentra un archivo manual en una ruta destino, se detiene sin
reemplazarlo. `--check` no escribe. Inicialización completa una prevalidación de
colisiones antes de copiar y nunca reemplaza archivos.

`migrate` produce un inventario de solo lectura. `--write-inventory` guarda ese
informe en un archivo nuevo y falla si ya existe; no mueve ni elimina fuentes.
Para adoptar contenido, prepara un manifiesto de migración aprobado que satisfaga
`ai-specs/sdd/schemas/migration-manifest.schema.json`, con identificador,
aprobador, fecha, ruta fuente y destino, acción `copy` y SHA-256 de cada fuente.
`--apply-manifest` exige `status: approved`, valida todos los elementos antes de
escribir, preserva cada fuente, no sobrescribe destinos, y rechaza secretos o
contenido cuyo hash haya cambiado. Los reportes son evidencia, no aprobación
automática; quien registra la aprobación es responsable de su legitimidad.

`validate` exige que la release corporativa esté publicada y aprobada.
`validate --structural-only` comprueba estructuras, esquemas, enlaces, trazabilidad,
adaptadores y patrones de secretos, pero omite explícitamente ese gate corporativo;
es apropiado para validación estructural en un fork o antes de la publicación y no
certifica gobernanza.

Los perfiles y comandos canónicos están en `ai-specs/.agents/` y
`ai-specs/.commands/`; las capacidades reutilizables están en `ai-specs/.skills/`.
Usa las skills `sdd-*` para activar etapas en clientes compatibles. Los comandos de
Copilot se proyectan como archivos `.prompt.md`; las skills se proyectan a los
directorios descubiertos por cada herramienta. Después de cambiar un origen,
regenera y revisa el diff del adaptador.

La validación de secretos es heurística. No reemplaza secret scanning corporativo,
revisión de gobierno, ni pruebas de ejecución en las versiones exactas de Copilot,
Claude Code y Cursor que utilice el equipo.
