"""Tests for project discovery and architecture document generation."""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from docx import Document

from mcp_architect.services.document_generator import (
    CANONICAL_SECTIONS,
    list_project_context,
    read_docx_text,
    resolve_project_directory,
    save_architecture_document,
)


class DocumentGeneratorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.workspace = tempfile.TemporaryDirectory()
        self.root = Path(self.workspace.name)
        (self.root / "doc-arq" / "template").mkdir(parents=True)
        (self.root / "doc-arq" / "proyectos" / "1005258-mancomunados" / "contexto").mkdir(
            parents=True
        )
        template = Document()
        template.add_heading("Plantilla de arquitectura", level=1)
        template.save(str(self.root / "doc-arq" / "template" / "documento-de-arquitectura.docx"))
        (self.root / "doc-arq" / "proyectos" / "1005258-mancomunados" / "contexto" / "fuente.docx").write_bytes(
            (self.root / "doc-arq" / "template" / "documento-de-arquitectura.docx").read_bytes()
        )

    def tearDown(self) -> None:
        self.workspace.cleanup()

    def test_resolves_unambiguous_project_directory(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(self.root)}):
            project_directory = resolve_project_directory()
        self.assertEqual(project_directory.name, "1005258-mancomunados")

    def test_resolves_project_by_partial_identifier(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(self.root)}):
            project_directory = resolve_project_directory("1005258")
        self.assertEqual(project_directory.name, "1005258-mancomunados")

    def test_requires_project_identifier_when_multiple_projects_exist(self) -> None:
        (self.root / "doc-arq" / "proyectos" / "another-project").mkdir()
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(self.root)}):
            with self.assertRaises(ValueError):
                resolve_project_directory()

    def test_lists_only_selected_project_context(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(self.root)}):
            files = list_project_context("1005258")
        self.assertEqual(len(files), 1)
        self.assertTrue(files[0]["path"].endswith("fuente.docx"))

    def test_extracts_context_docx_text(self) -> None:
        path = "doc-arq/proyectos/1005258-mancomunados/contexto/fuente.docx"
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(self.root)}):
            content = read_docx_text(path)
        self.assertIn("Plantilla de arquitectura", content)

    def test_generates_document_with_all_canonical_sections(self) -> None:
        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(self.root)}):
            output = save_architecture_document(
                project_identifier="1005258",
                title="Arquitectura Mancomunados",
                sections={
                    "Resumen ejecutivo": (
                        "La solución soporta oficinas.\n\n"
                        "| Capacidad | Beneficio |\n"
                        "| --- | --- |\n"
                        "| Atención | Continuidad operativa |"
                    )
                },
                sources=["contexto/fuente.docx"],
            )

        document = Document(output)
        headings = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.style.name.startswith("Heading")
        ]
        self.assertIn("13. Anexos", headings)
        self.assertGreaterEqual(len(headings), len(CANONICAL_SECTIONS))
        self.assertIn("Contenido", headings)
        self.assertEqual(len(document.tables), 1)

    def test_existing_document_is_preserved_and_versioned_output_is_created(self) -> None:
        project_directory = self.root / "doc-arq" / "proyectos" / "1005258-mancomunados"
        existing = project_directory / "documento-de-arquitectura.docx"
        existing.write_bytes(b"existing output")

        with patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": str(self.root)}):
            output = save_architecture_document(
                project_identifier="1005258",
                title="Arquitectura Mancomunados",
                sections={},
            )

        self.assertEqual(existing.read_bytes(), b"existing output")
        self.assertTrue(output.endswith("documento-de-arquitectura-v2.0.docx"))


if __name__ == "__main__":
    unittest.main()
