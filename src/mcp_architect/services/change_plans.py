"""Safe persistence for reviewable change plans."""

from __future__ import annotations

import re

from .workspace import resolve_workspace_path, save_workspace_markdown


PLAN_FILENAME_PATTERN = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9_-]*\.md$")
PLAN_DIRECTORY = "ai-specs/.changes"


def save_change_plan(filename: str, content: str, overwrite: bool = False) -> str:
    """Save a Markdown change plan only in ai-specs/.changes."""
    if not PLAN_FILENAME_PATTERN.fullmatch(filename):
        raise ValueError("Plan filename must be a simple .md filename without directories.")
    relative_path = f"{PLAN_DIRECTORY}/{filename}"
    destination = resolve_workspace_path(relative_path)
    if destination.parent != resolve_workspace_path(PLAN_DIRECTORY):
        raise ValueError("Change plans must stay inside ai-specs/.changes.")
    saved_path = save_workspace_markdown(relative_path, content, overwrite=overwrite)
    return f"Change plan saved: {saved_path}"
