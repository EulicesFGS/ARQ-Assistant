"""Tests for structural diagram comparison."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from io import StringIO

from architecture_diagram_modernizer.compare_cli import _load_graph, main
from architecture_diagram_modernizer.comparison import (
    compare_diagrams,
    comparison_markdown,
)
from architecture_diagram_modernizer.model import Diagram, Edge, Node


class DiagramComparisonTests(unittest.TestCase):
    def test_unique_labels_match_across_ids_and_visual_layout_is_ignored(self):
        baseline = Diagram(
            "Baseline",
            [Node("old-api", "API", 0, 0, 100, 40), Node("old-db", "Database", 150, 0, 100, 40)],
            [Edge("old-link", "old-api", "old-db", "reads")],
        )
        candidate = Diagram(
            "Candidate",
            [Node("api-v2", " API ", 300, 100, 120, 60), Node("db-v2", "Database", 500, 100, 100, 40)],
            [Edge("new-link", "api-v2", "db-v2", "reads")],
        )

        result = compare_diagrams(baseline, candidate)

        self.assertFalse(result.has_changes)
        self.assertEqual(result.warnings, ())

    def test_reports_node_and_relationship_modifications(self):
        baseline = Diagram(
            "Baseline",
            [Node("api", "API", 0, 0, 100, 40), Node("db", "Database", 150, 0, 100, 40)],
            [Edge("flow", "api", "db", "reads", kind="HTTP")],
        )
        candidate = Diagram(
            "Candidate",
            [Node("api", "API Gateway", 0, 0, 100, 40), Node("db", "Database", 150, 0, 100, 40)],
            [Edge("flow", "db", "api", "writes", kind="Event")],
        )

        result = compare_diagrams(baseline, candidate)
        changes = {(item.entity, item.action, item.identifier) for item in result.differences}

        self.assertIn(("elemento", "modificado", "api"), changes)
        self.assertIn(("relación", "modificada", "flow"), changes)
        report = comparison_markdown(result)
        self.assertIn("geometría", report)
        self.assertIn("API Gateway", report)

    def test_ambiguous_duplicate_labels_are_not_matched(self):
        baseline = Diagram("Base", [
            Node("api-one", "API", 0, 0, 100, 40),
            Node("api-two", "API", 120, 0, 100, 40),
        ])
        candidate = Diagram("Candidate", [Node("api-new", "API", 0, 0, 100, 40)])

        result = compare_diagrams(baseline, candidate)

        self.assertEqual(len(result.differences), 3)
        self.assertTrue(any("Emparejamiento ambiguo" in warning for warning in result.warnings))

    def test_cli_prints_a_comparison_report(self):
        with tempfile.TemporaryDirectory() as temporary:
            baseline = Path(temporary) / "baseline.mmd"
            candidate = Path(temporary) / "candidate.mmd"
            baseline.write_text("flowchart LR\nA[API] --> B[Database]\n", encoding="utf-8")
            candidate.write_text("flowchart LR\nA[API] --> B[Database]\nC[Queue]\n", encoding="utf-8")
            output = StringIO()
            with patch("sys.argv", ["architecture-diagram-compare", str(baseline), str(candidate)]):
                with patch("sys.stdout", output):
                    result = main()

        self.assertEqual(result, 0)
        self.assertIn("Agregado elemento", output.getvalue())

    def test_cli_rejects_unreviewed_image_input(self):
        with self.assertRaisesRegex(ValueError, "image inputs require reviewed extraction"):
            _load_graph(Path("diagram.png"))


if __name__ == "__main__":
    unittest.main()
