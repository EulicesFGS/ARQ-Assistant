"""Bounded file access constrained to the configured workspace root."""

from __future__ import annotations

import os
from pathlib import Path


MAX_WORKSPACE_FILE_BYTES = 1_000_000


def workspace_root() -> Path:
    """Return the resolved workspace root."""
    configured_root = os.environ.get("MCP_WORKSPACE_ROOT", ".")
    return Path(configured_root).expanduser().resolve()


def resolve_workspace_path(path: str) -> Path:
    """Resolve a path and reject traversal or symlink escapes from the workspace."""
    root = workspace_root()
    requested_path = Path(path).expanduser()
    candidate = requested_path if requested_path.is_absolute() else root / requested_path
    resolved_path = candidate.resolve()
    try:
        resolved_path.relative_to(root)
    except ValueError as error:
        raise ValueError("Path must stay inside MCP_WORKSPACE_ROOT.") from error
    return resolved_path


def read_workspace_text(path: str) -> str:
    """Read a bounded UTF-8 text file from within the workspace."""
    resolved_path = resolve_workspace_path(path)
    if not resolved_path.is_file():
        raise FileNotFoundError(f"Workspace file not found: {path}")
    if resolved_path.stat().st_size > MAX_WORKSPACE_FILE_BYTES:
        raise ValueError(f"Workspace file exceeds {MAX_WORKSPACE_FILE_BYTES} bytes.")
    return resolved_path.read_text(encoding="utf-8")


def save_workspace_markdown(path: str, content: str, overwrite: bool = False) -> str:
    """Save a bounded Markdown document without escaping the workspace."""
    if Path(path).suffix.casefold() != ".md":
        raise ValueError("Only Markdown files may be saved.")
    if len(content.encode("utf-8")) > MAX_WORKSPACE_FILE_BYTES:
        raise ValueError(f"Markdown content exceeds {MAX_WORKSPACE_FILE_BYTES} bytes.")

    destination = resolve_workspace_path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination = resolve_workspace_path(str(destination))

    if not overwrite and destination.exists():
        raise FileExistsError(f"Refusing to overwrite existing file: {destination}")
    mode = "w" if overwrite else "x"
    with destination.open(mode, encoding="utf-8", newline="\n") as output_file:
        output_file.write(content)
    return str(destination)
