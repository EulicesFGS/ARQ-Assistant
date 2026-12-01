"""Allowlisted catalog for canonical AI specifications and agent assets."""

from __future__ import annotations

import re
from pathlib import Path

from .workspace import read_workspace_text, resolve_workspace_path


SPECIFICATIONS: dict[str, str] = {
    "architecture-solution-document-specification": "ai-specs/specs/architecture-solution-document-specification.md",
    "mcp-architecture-assistant": "ai-specs/specs/mcp-architecture-assistant.md",
}

ASSET_DIRECTORIES: dict[str, str] = {
    "agents": "ai-specs/.agents",
    "commands": "ai-specs/.commands",
    "skills": "ai-specs/.skills",
    "changes": "ai-specs/.changes",
}
SAFE_IDENTIFIER = re.compile(r"^[a-zA-Z0-9_-]+$")


def _asset_entries(section: str) -> list[tuple[str, str]]:
    directory = resolve_workspace_path(ASSET_DIRECTORIES[section])
    if not directory.is_dir():
        return []

    root = workspace_root_path()
    if section == "skills":
        files = sorted(directory.rglob("*.md"))
        return [
            (
                path.parent.name if path.name == "SKILL.md" else f"{path.parent.name}-{path.stem}",
                str(path.relative_to(root)).replace("\\", "/"),
            )
            for path in files
        ]
    return [
        (path.stem, str(path.relative_to(root)).replace("\\", "/"))
        for path in sorted(directory.glob("*.md"))
    ]


def workspace_root_path() -> Path:
    """Get the resolved root used to format catalog paths."""
    return resolve_workspace_path(".")


def list_catalog(section: str) -> list[dict[str, str]]:
    """List allowlisted specification files or Markdown assets."""
    if section == "specs":
        entries = list(SPECIFICATIONS.items())
    elif section in ASSET_DIRECTORIES:
        entries = _asset_entries(section)
    else:
        raise ValueError(f"Unknown catalog section: {section}")

    results: list[dict[str, str]] = []
    for name, relative_path in entries:
        try:
            path = resolve_workspace_path(relative_path)
            if not path.is_file():
                continue
            content = read_workspace_text(relative_path)
        except (FileNotFoundError, ValueError):
            continue
        heading = next((line.lstrip("# ").strip() for line in content.splitlines() if line.startswith("#")), name)
        results.append({"name": name, "path": relative_path, "title": heading})
    return results


def read_catalog_item(section: str, name: str) -> str:
    """Read a named allowlisted specification or Markdown asset."""
    if not SAFE_IDENTIFIER.fullmatch(name):
        raise ValueError("Names may contain only letters, numbers, underscores, and hyphens.")
    if section == "specs":
        relative_path = SPECIFICATIONS.get(name)
        if relative_path is None:
            raise FileNotFoundError(f"Unknown specification: {name}")
    elif section in ("agents", "commands", "changes"):
        relative_path = f"{ASSET_DIRECTORIES[section]}/{name}.md"
    elif section == "skills":
        relative_path = f"{ASSET_DIRECTORIES[section]}/{name}/SKILL.md"
    else:
        raise ValueError(f"Unknown catalog section: {section}")
    return read_workspace_text(relative_path)


def catalog_paths(section: str) -> list[tuple[str, str]]:
    """Return safe name/path pairs used by the search service."""
    if section == "specs":
        return list(SPECIFICATIONS.items())
    if section not in ASSET_DIRECTORIES:
        raise ValueError(f"Unknown catalog section: {section}")
    return _asset_entries(section)
