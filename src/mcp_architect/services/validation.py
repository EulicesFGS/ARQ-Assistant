"""Static checks for canonical AI specifications and their local links."""

from __future__ import annotations

import re

from .workspace import read_workspace_text, resolve_workspace_path


REQUIRED_FILES = (
    "ai-specs/specs/base-standards.md",
    "ai-specs/specs/documentation-standards.md",
    "ai-specs/specs/mcp-architecture-assistant.md",
)
MARKDOWN_LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def validate_ai_specs() -> str:
    """Check required canonical files and local Markdown links under ai-specs."""
    root = resolve_workspace_path(".")
    errors: list[str] = []

    for relative_path in REQUIRED_FILES:
        if not resolve_workspace_path(relative_path).is_file():
            errors.append(f"Missing required file: {relative_path}")

    specs_directory = resolve_workspace_path("ai-specs")
    for markdown_file in sorted(specs_directory.rglob("*.md")):
        relative_source = markdown_file.relative_to(root).as_posix()
        content = read_workspace_text(relative_source)
        for match in MARKDOWN_LINK_PATTERN.finditer(content):
            target = match.group(1).split("#", 1)[0].strip().strip("<>")
            if not target or target.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            target_path = (markdown_file.parent / target).resolve()
            try:
                target_path.relative_to(root)
            except ValueError:
                errors.append(f"{relative_source}: link escapes workspace: {target}")
                continue
            if not target_path.exists():
                line_number = content.count("\n", 0, match.start()) + 1
                errors.append(f"{relative_source}:{line_number}: broken link: {target}")

    if errors:
        return "Validation failed:\n- " + "\n- ".join(errors)
    return "Validation passed: required ai-specs files exist and local Markdown links resolve."
