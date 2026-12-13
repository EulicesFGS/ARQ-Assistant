"""Static checks for canonical AI specifications and SDD consistency."""

from __future__ import annotations

from .sdd_tooling import validate_sdd
from .workspace import resolve_workspace_path


def validate_ai_specs() -> str:
    """Validate canonical SDD assets, traceability, security, and adapters."""
    errors = validate_sdd(resolve_workspace_path("."))
    if errors:
        return "Validation failed:\n- " + "\n- ".join(errors)
    return "Validation passed: canonical SDD assets, traceability, policy, and adapters are consistent."
