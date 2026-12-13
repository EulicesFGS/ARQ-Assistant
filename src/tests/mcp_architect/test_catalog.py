"""Tests for the canonical ai-specs catalog."""

from __future__ import annotations

import os
import unittest
from pathlib import Path
from unittest.mock import patch

from mcp_architect.services.spec_catalog import list_catalog, read_catalog_item


WORKSPACE_ROOT = Path(__file__).resolve().parents[3]


class CatalogTests(unittest.TestCase):
    def test_catalog_entries_resolve_to_existing_canonical_files(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(WORKSPACE_ROOT)}):
            for section in ("specs", "agents", "commands", "skills"):
                with self.subTest(section=section):
                    for entry in list_catalog(section):
                        self.assertTrue((WORKSPACE_ROOT / entry["path"]).is_file())

    def test_skill_read_uses_canonical_skill_directory(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(WORKSPACE_ROOT)}):
            content = read_catalog_item("skills", "archimate-elements")
        self.assertIn("# Catálogo de elementos ArchiMate", content)

    def test_removed_nonexistent_specification_is_not_allowlisted(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(WORKSPACE_ROOT)}):
            with self.assertRaises(FileNotFoundError):
                read_catalog_item("specs", "backend_standards")

    def test_architecture_standard_is_the_canonical_command(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(WORKSPACE_ROOT)}):
            specification = read_catalog_item("specs", "architecture-solution-document-specification")
            command = read_catalog_item("commands", "standard-doc-ARQ")
        self.assertEqual(specification, command)
        self.assertIn("Iteraciones y controles del documento", specification)

    def test_architecture_documentation_standard_is_allowlisted(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(WORKSPACE_ROOT)}):
            content = read_catalog_item("specs", "architecture-solution-document-specification")
        self.assertIn("# Estándar de documentación de arquitectura", content)


if __name__ == "__main__":
    unittest.main()
