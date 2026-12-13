"""Tests for bounded workspace file access."""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from mcp_architect.services.change_plans import save_change_plan
from mcp_architect.services.workspace import (
    read_workspace_text,
    resolve_workspace_path,
    save_workspace_markdown,
)


class WorkspaceTests(unittest.TestCase):
    def test_resolve_workspace_path_rejects_parent_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory) / "workspace"
            root.mkdir()
            with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(root)}):
                with self.assertRaises(ValueError):
                    resolve_workspace_path("../outside.txt")

    def test_save_markdown_refuses_overwrite_by_default(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            destination = root / "notes.md"
            destination.write_text("original", encoding="utf-8")
            with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(root)}):
                with self.assertRaises(FileExistsError):
                    save_workspace_markdown("notes.md", "replacement")
            self.assertEqual(destination.read_text(encoding="utf-8"), "original")

    def test_read_workspace_text_reads_utf8_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "spec.md").write_text("contenido", encoding="utf-8")
            with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(root)}):
                self.assertEqual(read_workspace_text("spec.md"), "contenido")

    def test_change_plan_is_saved_only_under_canonical_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "ai-specs" / ".changes").mkdir(parents=True)
            with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(root)}):
                result = save_change_plan("PLAN-1.md", "# Plan")
                self.assertIn("ai-specs/.changes/PLAN-1.md", result.replace("\\", "/"))
                with self.assertRaises(FileExistsError):
                    save_change_plan("PLAN-1.md", "# Replacement")
                with self.assertRaises(ValueError):
                    save_change_plan("../outside.md", "# Outside")


if __name__ == "__main__":
    unittest.main()
