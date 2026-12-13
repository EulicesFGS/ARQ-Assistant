"""MCP interface for querying and maintaining the canonical ai-specs tree."""

from __future__ import annotations

import json
import os
import re

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.utilities.types import Image

from architecture_diagram_modernizer.service import (
    load_diagram,
    modernize,
    report_markdown,
    save_results,
)
from architecture_diagram_modernizer.coverage import evaluate

from .services.change_plans import save_change_plan as persist_change_plan
from .services.context_search import search_context as search_spec_context
from .services.document_generator import (
    list_project_context,
    read_docx_text as extract_docx_text,
    read_pptx_text as extract_pptx_text,
    resolve_project_directory,
    save_architecture_document,
)
from .services.spec_catalog import list_catalog, read_catalog_item
from .services.validation import validate_ai_specs as run_ai_specs_validation
from .services.workspace import read_workspace_text, resolve_workspace_path, save_workspace_markdown


mcp = FastMCP(
    "mcp-architect",
    host="0.0.0.0",
    port=int(os.environ.get("MCP_PORT", "8000")),
)


@mcp.tool(name="modernize_architecture_diagram")
def modernize_architecture_diagram(
    input_path: str,
    output_path: str,
    view_id: str | None = None,
    geometry_only: bool = False,
    language: str = "spa",
    layout: str = "preserve",
    reference_path: str | None = None,
    report_md_path: str | None = None,
    report_html_path: str | None = None,
    recognize_semantics: bool = False,
) -> str:
    """Convert a workspace diagram to draw.io, optionally proposing label-based semantics."""
    source = resolve_workspace_path(input_path)
    output = resolve_workspace_path(output_path)
    report_md = resolve_workspace_path(report_md_path) if report_md_path else None
    report_html = resolve_workspace_path(report_html_path) if report_html_path else None
    diagram = modernize(
        load_diagram(source, view_id=view_id, ocr=not geometry_only, language=language),
        layout=layout,
        recognize_semantics=recognize_semantics,
    )
    coverage = None
    if reference_path:
        reference = resolve_workspace_path(reference_path)
        if reference.stat().st_size > 20_000_000:
            raise ValueError("Reference exceeds the 20 MB limit.")
        coverage = evaluate(diagram, reference.read_text(encoding="utf-8-sig"))
    save_results(diagram, output, report_md=report_md, report_html_path=report_html, coverage=coverage)
    return f"Saved: {output}\n\n{report_markdown(diagram, coverage)}"


@mcp.tool(name="read_local_requirements")
def read_local_requirements(path: str = "requirements.txt") -> str:
    """Read a UTF-8 requirements or specification file from the workspace."""
    return read_workspace_text(path)


@mcp.tool(name="leer_requisitos_locales")
def leer_requisitos_locales(path: str = "requirements.txt") -> str:
    """Compatibility alias for read_local_requirements."""
    return read_local_requirements(path)


@mcp.tool(name="resolve_project")
def resolve_project(project_reference: str | None = None) -> str:
    """Resolve one project directory, or require a reference for ambiguous projects."""
    return str(resolve_project_directory(project_reference))


@mcp.tool(name="list_project_context")
def list_project_context_files(project_reference: str | None = None) -> list[dict[str, str]]:
    """List the evidence files available in one project's context directory."""
    project_directory = resolve_project_directory(project_reference)
    return list_project_context(project_directory.name)


@mcp.tool(name="read_docx_text")
def read_docx_text(path: str) -> str:
    """Extract text and table values from a DOCX file."""
    return extract_docx_text(path)


@mcp.tool(name="read_pptx_text")
def read_pptx_text(path: str) -> str:
    """Extract text and table values from a PPTX file."""
    return extract_pptx_text(path)


@mcp.tool(name="read_project_image")
def read_project_image(path: str) -> Image:
    """Return a project image from the workspace for visual context inspection."""
    image_path = resolve_workspace_path(path)
    if image_path.suffix.casefold() not in {".png", ".jpg", ".jpeg", ".gif", ".webp"}:
        raise ValueError("The project image must be PNG, JPEG, GIF, or WebP.")
    if not image_path.is_file():
        raise FileNotFoundError(f"Workspace image not found: {path}")
    return Image(path=image_path)


@mcp.tool(name="save_architecture_document")
def save_document(
    project_reference: str | None,
    title: str,
    sections: dict[str, str],
    sources: list[str] | None = None,
    overwrite: bool = False,
) -> str:
    """Generate and verify a DOCX architecture document for a project."""
    if project_reference is None:
        project_identifier = resolve_project_directory().name
    else:
        project_identifier = project_reference
    saved_path = save_architecture_document(
        project_identifier=project_identifier,
        title=title,
        sections=sections,
        sources=sources or [],
        overwrite=overwrite,
    )
    return f"Architecture document saved: {saved_path}"


@mcp.tool(name="save_markdown_file")
def save_markdown_file(path: str, content: str, overwrite: bool = False) -> str:
    """Save Markdown in the mounted workspace; refuse accidental overwrites."""
    saved_path = save_workspace_markdown(path, content, overwrite=overwrite)
    return f"Markdown document saved: {saved_path}"


@mcp.tool(name="guardar_archivo_markdown")
def guardar_archivo_markdown(path: str, content: str, overwrite: bool = False) -> str:
    """Compatibility alias for save_markdown_file."""
    return save_markdown_file(path, content, overwrite=overwrite)


@mcp.tool(name="validate_mermaid_structure")
def validate_mermaid_structure(content: str) -> str:
    """Perform lightweight structural checks on fenced Mermaid blocks."""
    blocks = re.findall(r"```mermaid\s*\n(.*?)```", content, flags=re.DOTALL | re.IGNORECASE)
    if not blocks:
        return "Validation failed: no fenced Mermaid diagram was found."

    declaration = re.compile(
        r"^(flowchart|graph|sequenceDiagram|classDiagram|stateDiagram(?:-v2)?|"
        r"erDiagram|journey|gantt|pie|mindmap|timeline|gitGraph)\b"
    )
    errors: list[str] = []
    for block_number, block in enumerate(blocks, start=1):
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if not lines:
            errors.append(f"Diagram {block_number} is empty.")
            continue
        if not declaration.match(lines[0]):
            errors.append(f"Diagram {block_number} has no recognized Mermaid declaration.")
        if sum(line == "end" for line in lines) > sum(line.startswith("subgraph ") for line in lines):
            errors.append(f"Diagram {block_number} has an unmatched subgraph end.")

    if errors:
        return "Validation failed:\n- " + "\n- ".join(errors)
    return (
        f"Structural validation passed for {len(blocks)} Mermaid diagram(s). "
        "This check does not replace Mermaid rendering or draw.io validation."
    )


@mcp.tool(name="verificar_sintaxis_mermaid")
def verificar_sintaxis_mermaid(content: str) -> str:
    """Compatibility alias for validate_mermaid_structure."""
    return validate_mermaid_structure(content)


@mcp.tool(name="list_ai_specs")
def list_ai_specs() -> str:
    """List canonical specifications, agents, commands, skills, and plans."""
    sections = ("specs", "agents", "commands", "skills", "changes")
    return json.dumps(
        {section: list_catalog(section) for section in sections},
        ensure_ascii=False,
        indent=2,
    )


@mcp.tool(name="read_specification")
def read_specification(name: str) -> str:
    """Read a named canonical specification from ai-specs/specs."""
    return read_catalog_item("specs", name)


@mcp.tool(name="read_agent_definition")
def read_agent_definition(name: str) -> str:
    """Read a named role definition from ai-specs/.agents."""
    return read_catalog_item("agents", name)


@mcp.tool(name="read_reusable_command")
def read_reusable_command(name: str) -> str:
    """Read a named workflow command from ai-specs/.commands."""
    return read_catalog_item("commands", name)


@mcp.tool(name="read_skill_definition")
def read_skill_definition(name: str) -> str:
    """Read the main SKILL.md file for a named canonical skill."""
    return read_catalog_item("skills", name)


@mcp.tool(name="search_context")
def search_context(query: str, sections: list[str] | None = None, max_results: int = 8) -> str:
    """Search ai-specs and return ranked snippets with source paths and line numbers."""
    return search_spec_context(query, sections=sections, max_results=max_results)


@mcp.tool(name="save_change_plan")
def save_change_plan(filename: str, content: str, overwrite: bool = False) -> str:
    """Save a reviewable Markdown plan in ai-specs/changes only."""
    return persist_change_plan(filename, content, overwrite=overwrite)


@mcp.tool(name="validate_ai_specs")
def validate_ai_specs() -> str:
    """Check required ai-specs files and local Markdown links."""
    return run_ai_specs_validation()


@mcp.resource("ai-specs://catalog")
def ai_specs_catalog_resource() -> str:
    """Expose a read-only snapshot of the ai-specs catalog."""
    return list_ai_specs()


@mcp.resource("ai-specs://specs/{name}")
def specification_resource(name: str) -> str:
    """Expose one allowlisted specification as a read-only MCP resource."""
    return read_specification(name)


@mcp.prompt(name="plan_change")
def plan_change(requirement_path: str) -> str:
    """Guide an agent to prepare a change plan from a local requirement."""
    return (
        f"Read the requirement at {requirement_path} with read_local_requirements. "
        "Use search_context to find relevant rules and read_specification for canonical sources. "
        "Prepare a concise implementation plan with scope, affected files, ordered steps, "
        "acceptance criteria, risks, and documentation updates. Clearly label inferences. "
        "Save the proposed plan with save_change_plan and leave it for human review."
    )


@mcp.prompt(name="review_ai_specs")
def review_ai_specs(document_path: str) -> str:
    """Guide an agent to review documentation against canonical specifications."""
    return (
        f"Read {document_path} with read_local_requirements. Use search_context and "
        "read_specification to compare it with relevant canonical project rules. "
        "Run validate_ai_specs for mechanical link checks. "
        "Report actionable inconsistencies with file and line references; "
        "separate verifiable issues from semantic inferences. Do not edit files."
    )


if __name__ == "__main__":
    mcp.run(transport="sse")
