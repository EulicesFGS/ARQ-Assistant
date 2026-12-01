"""Bounded lexical search over the canonical AI specification catalog."""

from __future__ import annotations

import re

from .spec_catalog import catalog_paths
from .workspace import read_workspace_text


SEARCH_SECTIONS = ("specs", ".agents", ".commands", ".skills", ".changes")
TOKEN_PATTERN = re.compile(r"[a-zA-Z0-9_-]{2,}")


def search_context(query: str, sections: list[str] | None = None, max_results: int = 8) -> str:
    """Find relevant lines and return source paths and line numbers."""
    terms = {term.casefold() for term in TOKEN_PATTERN.findall(query)}
    if not terms:
        raise ValueError("Query must contain at least one searchable term.")
    if not 1 <= max_results <= 20:
        raise ValueError("max_results must be between 1 and 20.")

    selected_sections = sections or list(SEARCH_SECTIONS)
    invalid_sections = set(selected_sections) - set(SEARCH_SECTIONS)
    if invalid_sections:
        raise ValueError(f"Unknown search sections: {', '.join(sorted(invalid_sections))}")

    matches: list[tuple[int, str, int, str]] = []
    for section in selected_sections:
        for _, relative_path in catalog_paths(section):
            content = read_workspace_text(relative_path)
            for line_number, line in enumerate(content.splitlines(), start=1):
                folded_line = line.casefold()
                score = sum(folded_line.count(term) for term in terms)
                if score:
                    matches.append((score, relative_path, line_number, line.strip()[:400]))

    matches.sort(key=lambda item: (-item[0], item[1], item[2]))
    if not matches:
        return "No matching context found in ai-specs."
    return "\n".join(
        f"[{path}:{line_number}] (score {score}) {snippet}"
        for score, path, line_number, snippet in matches[:max_results]
    )
