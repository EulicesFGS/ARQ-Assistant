"""Project discovery and architecture document generation."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from docx import Document

from .workspace import resolve_workspace_path


PROJECTS_DIRECTORY = "repository/proyectos"
TEMPLATE_PATH = "repository/template/documento-de-arquitectura.docx"
PLACEHOLDER_PROJECT_DIRECTORY = "[#-iniciativia-proyecto]-[nombre-proyecto]"

CANONICAL_SECTIONS: tuple[str, ...] = (
    "Resumen ejecutivo",
    "Decisiones, restricciones y supuestos de arquitectura",
    "Principios y estándares de arquitectura",
    "Vista de alto nivel (Arquitectura To-Be)",
    "Arquitectura de aplicaciones",
    "Arquitectura de datos",
    "Arquitectura de infraestructura y despliegue",
    "Arquitectura de integración",
    "Aspectos transversales - Seguridad",
    "Aspectos transversales - Requerimientos no funcionales",
    "DevOps y ciclo de vida",
    "Estrategia de migración y evolución",
    "Anexos",
)


def normalize_project_identifier(project_identifier: str) -> str:
    """Normalize a project identifier for use in a directory name."""
    normalized = project_identifier.strip().lower()
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized)
    return normalized.strip("-")


def list_project_context(project_identifier: str) -> list[dict[str, str]]:
    """List evidence files for one project without entering other projects."""
    project_directory = resolve_project_directory(project_identifier)
    context_directory = project_directory / "contexto"
    if not context_directory.is_dir():
        return []

    return [
        {
            "path": str(path.relative_to(resolve_workspace_path("."))).replace("\\", "/"),
            "type": path.suffix.casefold(),
        }
        for path in sorted(context_directory.rglob("*"))
        if path.is_file()
    ]


def resolve_project_directory(project_reference: str | None = None) -> Path:
    """Resolve an explicit project directory or an unambiguous sole project."""
    projects_directory = resolve_workspace_path(PROJECTS_DIRECTORY)
    if not projects_directory.is_dir():
        raise FileNotFoundError(f"Projects directory not found: {PROJECTS_DIRECTORY}")

    if project_reference:
        normalized = normalize_project_identifier(project_reference)
        candidates = [
            directory
            for directory in projects_directory.iterdir()
            if directory.is_dir()
            and directory.name != PLACEHOLDER_PROJECT_DIRECTORY
            and (
                normalized == normalize_project_identifier(directory.name)
                or normalize_project_identifier(directory.name).startswith(normalized + "-")
                or normalized in normalize_project_identifier(directory.name)
            )
        ]
        if len(candidates) == 1:
            return candidates[0]
        if len(candidates) > 1:
            raise ValueError(f"Ambiguous project reference: {project_reference}")
        raise FileNotFoundError(f"Project directory not found: {project_reference}")

    candidates = [
        directory
        for directory in projects_directory.iterdir()
        if directory.is_dir()
        and directory.name != PLACEHOLDER_PROJECT_DIRECTORY
    ]
    if len(candidates) == 1:
        return candidates[0]
    if not candidates:
        raise FileNotFoundError("No project directory is available.")
    raise ValueError("Project identifier is required because multiple project directories exist.")


def read_docx_text(path: str) -> str:
    """Extract paragraph and table text from a DOCX file."""
    resolved_path = resolve_workspace_path(path)
    if resolved_path.suffix.casefold() != ".docx":
        raise ValueError("The file must use the .docx extension.")

    document = Document(str(resolved_path))
    lines: list[str] = []
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            lines.append(paragraph.text.strip())
    for table_index, table in enumerate(document.tables, start=1):
        lines.append(f"[Table {table_index}]")
        for row in table.rows:
            lines.append(" | ".join(cell.text.strip().replace("\n", " ") for cell in row.cells))
    return "\n".join(lines)


def read_pptx_text(path: str) -> str:
    """Extract slide text from a PPTX file."""
    try:
        from pptx import Presentation
    except ImportError as error:
        raise RuntimeError(
            "PPTX support is unavailable; install the declared python-pptx dependency."
        ) from error

    resolved_path = resolve_workspace_path(path)
    if resolved_path.suffix.casefold() != ".pptx":
        raise ValueError("The file must use the .pptx extension.")

    presentation = Presentation(str(resolved_path))
    lines: list[str] = []
    for slide_number, slide in enumerate(presentation.slides, start=1):
        lines.append(f"[Slide {slide_number}]")
        for shape in slide.shapes:
            if getattr(shape, "has_text_frame", False):
                text = shape.text.strip()
                if text:
                    lines.append(text)
            if getattr(shape, "has_table", False):
                for row in shape.table.rows:
                    lines.append(" | ".join(cell.text.strip().replace("\n", " ") for cell in row.cells))
    return "\n".join(lines)


def _next_output_path(project_directory: Path) -> Path:
    """Return an unused versioned DOCX path."""
    existing = sorted(project_directory.glob("documento-de-arquitectura*.docx"))
    if not existing:
        return project_directory / "documento-de-arquitectura.docx"

    versions = [
        int(match.group(1))
        for path in existing
        if (match := re.search(r"-v(\d+)(?:\.|\.docx$)", path.name))
    ]
    next_version = max(versions, default=1) + 1
    return project_directory / f"documento-de-arquitectura-v{next_version}.0.docx"


def _remove_all_body_content(document: Document) -> None:
    """Keep the template's document settings while replacing its body."""
    body = document._element.body
    for child in list(body):
        if child.tag.endswith("}sectPr"):
            continue
        body.remove(child)


def _add_markdown_text(document: Document, content: str) -> None:
    """Add plain or lightly structured Markdown content to the document."""
    lines = content.splitlines()
    line_index = 0
    while line_index < len(lines):
        raw_line = lines[line_index]
        line = raw_line.strip()
        if line.startswith("|"):
            table_rows: list[list[str]] = []
            while line_index < len(lines) and lines[line_index].strip().startswith("|"):
                cells = [cell.strip() for cell in lines[line_index].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                    table_rows.append(cells)
                line_index += 1
            if table_rows:
                column_count = max(len(row) for row in table_rows)
                table = document.add_table(rows=0, cols=column_count)
                table.style = "Table Grid"
                for row_index, row_values in enumerate(table_rows):
                    cells = table.add_row().cells
                    for column_index, cell in enumerate(cells):
                        value = row_values[column_index] if column_index < len(row_values) else ""
                        cell.text = value
                        if row_index == 0:
                            for run in cell.paragraphs[0].runs:
                                run.bold = True
            continue
        if not line:
            line_index += 1
            continue
        if line.startswith("### "):
            document.add_heading(line[4:].strip(), level=3)
        elif line.startswith("## "):
            document.add_heading(line[3:].strip(), level=2)
        elif line.startswith("# "):
            document.add_heading(line[2:].strip(), level=1)
        elif line.startswith(("- ", "* ", "• ")):
            document.add_paragraph(line[2:].strip(), style="List Bullet")
        elif re.match(r"^\d+\.\s+", line):
            document.add_paragraph(re.sub(r"^\d+\.\s+", "", line), style="List Number")
        else:
            document.add_paragraph(line)
        line_index += 1


def save_architecture_document(
    project_identifier: str,
    title: str,
    sections: dict[str, str],
    sources: Iterable[str] = (),
    overwrite: bool = False,
) -> str:
    """Copy the institutional template and write a validated architecture DOCX."""
    project_directory = resolve_project_directory(project_identifier)
    template_path = resolve_workspace_path(TEMPLATE_PATH)
    if not template_path.is_file():
        raise FileNotFoundError(f"Template not found: {TEMPLATE_PATH}")

    project_directory.mkdir(parents=True, exist_ok=True)
    base_output = project_directory / "documento-de-arquitectura.docx"
    if overwrite:
        output_path = base_output
        output_path.unlink(missing_ok=True)
    else:
        output_path = _next_output_path(project_directory)

    document = Document(str(template_path))
    _remove_all_body_content(document)

    document.add_heading(title or "Documento de Arquitectura", level=1)
    document.add_paragraph("Documento orientado a negocio")
    document.add_heading("Contenido", level=2)
    for section_name in CANONICAL_SECTIONS:
        document.add_paragraph(section_name, style="List Bullet")

    section_names = set(sections)
    unknown_sections = sorted(section_names - set(CANONICAL_SECTIONS))
    if unknown_sections:
        raise ValueError(
            "Unknown document sections: " + ", ".join(unknown_sections)
        )

    for number, section_name in enumerate(CANONICAL_SECTIONS, start=1):
        document.add_heading(f"{number}. {section_name}", level=1)
        content = sections.get(section_name, "").strip()
        if content:
            _add_markdown_text(document, content)
        else:
            document.add_paragraph(
                "[Por confirmar: completar esta sección con evidencia verificable.]"
            )

    document.add_heading("Fuentes consultadas", level=2)
    source_list = [source for source in sources if source.strip()]
    if source_list:
        for source in source_list:
            document.add_paragraph(source.strip(), style="List Bullet")
    else:
        document.add_paragraph(
            "[Por confirmar: registrar las fuentes consultadas y su ubicación.]"
        )

    document.save(str(output_path))
    resolved_output = resolve_workspace_path(str(output_path))
    verification = Document(str(resolved_output))
    headings = [
        paragraph.text
        for paragraph in verification.paragraphs
        if paragraph.style.name.startswith("Heading")
    ]
    expected_headings = [
        f"{number}. {section}"
        for number, section in enumerate(CANONICAL_SECTIONS, start=1)
    ]
    section_positions = [headings.index(heading) for heading in expected_headings if heading in headings]
    if len(section_positions) != len(expected_headings) or section_positions != sorted(section_positions):
        raise ValueError("Generated DOCX does not contain all canonical sections in order.")
    return str(resolved_output)
