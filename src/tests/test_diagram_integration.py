"""Integration tests for the modernizer interfaces and image limitations."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np

from architecture_diagram_modernizer.image import (
    _arrow_at,
    _arrow_at_endpoints,
    _rectangles,
    _route,
    read_image,
)
from architecture_diagram_modernizer.service import load_diagram, modernize, save_results
from mcp_architect.server import modernize_architecture_diagram


class DiagramIntegrationTests(unittest.TestCase):
    def test_arrow_candidates_and_orthogonal_route(self):
        image = np.full((100, 100, 3), 255, dtype=np.uint8)
        cv2.line(image, (30, 45), (40, 50), (0, 0, 0), 2)
        cv2.line(image, (30, 55), (40, 50), (0, 0, 0), 2)
        self.assertEqual(_arrow_at(image, (40, 50), (-1, 0)), "open")
        image[:] = 255
        cv2.fillPoly(image, [np.array([[40, 50], [30, 44], [30, 56]])], (0, 0, 0))
        self.assertEqual(_arrow_at(image, (40, 50), (-1, 0)), "closed")
        route = _route([(10, 50, 100, 50), (100, 50, 100, 130), (100, 130, 220, 130)],
                       (0, 30, 10, 40), (220, 110, 10, 40))
        self.assertEqual(route, [(100, 50), (100, 130)])

    def test_arrow_probe_finds_a_head_slightly_outside_target_border(self):
        image = np.full((100, 300, 3), 255, dtype=np.uint8)
        cv2.line(image, (40, 50), (184, 50), (0, 0, 0), 2)
        cv2.fillPoly(image, [np.array([[196, 50], [184, 43], [184, 57]])], (0, 0, 0))

        self.assertEqual(
            _arrow_at_endpoints(image, [(196, 50)], (200, 20, 60, 60)),
            "closed",
        )

    def test_detects_nested_synthetic_container(self):
        image = np.full((400, 600, 3), 255, dtype=np.uint8)
        cv2.rectangle(image, (30, 30), (560, 360), (0, 0, 0), 2)
        cv2.rectangle(image, (70, 90), (190, 170), (0, 0, 0), 2)
        cv2.rectangle(image, (350, 200), (480, 280), (0, 0, 0), 2)
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "nested.png"
            source.write_bytes(cv2.imencode(".png", image)[1].tobytes())
            diagram = read_image(source, ocr=False)
        self.assertEqual(len([node for node in diagram.nodes if node.kind == "container"]), 1)
        self.assertEqual(len([node for node in diagram.nodes if node.parent]), 2)

    def test_detects_pastel_background_container(self):
        image = np.full((400, 600, 3), 255, dtype=np.uint8)
        cv2.rectangle(image, (30, 30), (560, 360), (225, 245, 251), -1)
        cv2.rectangle(image, (80, 80), (180, 140), (0, 0, 0), 2)
        cv2.rectangle(image, (350, 200), (450, 260), (0, 0, 0), 2)
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "pastel.png"
            source.write_bytes(cv2.imencode(".png", image)[1].tobytes())
            diagram = read_image(source, ocr=False)
        self.assertEqual(len([node for node in diagram.nodes if node.kind == "container"]), 1)
        self.assertEqual(len([node for node in diagram.nodes if node.parent]), 2)

    def test_detects_nested_colored_containers_without_duplicate_frames(self):
        image = np.full((420, 620, 3), 255, dtype=np.uint8)
        cv2.rectangle(image, (20, 20), (600, 390), (225, 245, 251), -1)
        cv2.rectangle(image, (300, 70), (570, 350), (247, 250, 235), -1)
        for first, second in (
            ((60, 80), (180, 140)), ((60, 220), (180, 280)),
            ((350, 100), (450, 150)), ((450, 230), (540, 290)),
        ):
            cv2.rectangle(image, first, second, (0, 0, 0), 2)
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "nested-colored.png"
            source.write_bytes(cv2.imencode(".png", image)[1].tobytes())
            diagram = read_image(source, ocr=False)
        containers = [node for node in diagram.nodes if node.kind == "container"]
        self.assertEqual(len(containers), 2)
        self.assertIsNone(containers[0].parent)
        self.assertEqual(containers[1].parent, containers[0].id)

    def test_connector_route_is_not_promoted_to_component_box(self):
        image = np.full((260, 280, 3), 255, dtype=np.uint8)
        route = np.array([
            [17, 23], [45, 56], [219, 56], [241, 22],
            [242, 234], [226, 204], [42, 204], [19, 238],
        ])
        cv2.polylines(image, [route], True, (0, 0, 0), 2)
        self.assertNotIn((17, 22, 226, 217), _rectangles(image))

    def test_geometry_only_image_is_labeled_as_proposed(self):
        image = np.full((220, 500, 3), 255, dtype=np.uint8)
        cv2.rectangle(image, (30, 60), (150, 140), (0, 0, 0), 2)
        cv2.rectangle(image, (340, 60), (460, 140), (0, 0, 0), 2)
        cv2.line(image, (150, 100), (340, 100), (0, 0, 0), 2)
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "diagram.png"
            source.write_bytes(cv2.imencode(".png", image)[1].tobytes())
            diagram = read_image(source, ocr=False)
        self.assertGreaterEqual(len(diagram.nodes), 2)
        self.assertTrue(diagram.edges)
        self.assertTrue(all(edge.proposed for edge in diagram.edges))
        self.assertTrue(any("OCR desactivado" in warning for warning in diagram.warnings))
        self.assertTrue(any("Cobertura desconocida" in warning for warning in diagram.warnings))

    def test_image_reconstructs_bent_flow_and_arrow_orientation(self):
        image = np.full((260, 500, 3), 255, dtype=np.uint8)
        cv2.rectangle(image, (30, 70), (150, 150), (0, 0, 0), 2)
        cv2.rectangle(image, (340, 150), (460, 230), (0, 0, 0), 2)
        cv2.line(image, (150, 110), (240, 110), (0, 0, 0), 2)
        cv2.line(image, (240, 110), (240, 190), (0, 0, 0), 2)
        cv2.line(image, (240, 190), (340, 190), (0, 0, 0), 2)
        cv2.fillPoly(image, [np.array([[340, 190], [327, 183], [327, 197]])], (0, 0, 0))
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "bent-flow.png"
            source.write_bytes(cv2.imencode(".png", image)[1].tobytes())
            diagram = read_image(source, ocr=False)
        self.assertEqual(len(diagram.edges), 1)
        edge = diagram.edges[0]
        self.assertEqual((edge.source, edge.target), (diagram.nodes[0].id, diagram.nodes[1].id))
        self.assertEqual(edge.kind, "arrow-closed")
        self.assertGreaterEqual(len(edge.points), 1)
        self.assertTrue(edge.proposed)

    def test_arrow_probe_uses_the_node_border_side_for_tall_targets(self):
        image = np.full((500, 500, 3), 255, dtype=np.uint8)
        cv2.rectangle(image, (30, 60), (150, 140), (0, 0, 0), 2)
        cv2.rectangle(image, (340, 20), (460, 450), (0, 0, 0), 2)
        cv2.line(image, (150, 100), (327, 100), (0, 0, 0), 2)
        cv2.fillPoly(image, [np.array([[340, 100], [327, 92], [327, 108]])], (0, 0, 0))
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "tall-target.png"
            source.write_bytes(cv2.imencode(".png", image)[1].tobytes())
            diagram = read_image(source, ocr=False)
        self.assertEqual(len(diagram.edges), 1)
        edge = diagram.edges[0]
        source_node, target_node = sorted(diagram.nodes, key=lambda node: node.x)
        self.assertEqual(edge.source, source_node.id)
        self.assertEqual(edge.target, target_node.id)
        self.assertEqual(edge.kind, "arrow-closed")

    def test_missing_ocr_is_reported_instead_of_silent_fallback(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "diagram.png"
            source.write_bytes(b"not an image")
            with patch("architecture_diagram_modernizer.image.shutil.which", return_value=None):
                with self.assertRaisesRegex(RuntimeError, "Tesseract"):
                    read_image(source)

    def test_mcp_conversion_respects_workspace_and_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as temporary, patch.dict(os.environ, {"MCP_WORKSPACE_ROOT": temporary}):
            root = Path(temporary)
            (root / "input.mmd").write_text('flowchart LR\nA["Azure AKS"] --> B', encoding="utf-8")
            result = modernize_architecture_diagram(
                "input.mmd", "result.drawio", report_md_path="report.md",
                recognize_semantics=True,
            )
            self.assertIn("Saved:", result)
            self.assertIn("cloud-provider=azure", result)
            self.assertTrue((root / "result.drawio").is_file())
            self.assertTrue((root / "report.md").is_file())
            self.assertEqual(
                load_diagram(root / "result.drawio").nodes[0].classifications[0].value,
                "azure",
            )
            with self.assertRaises(FileExistsError):
                modernize_architecture_diagram("input.mmd", "result.drawio")
            with self.assertRaises(ValueError):
                modernize_architecture_diagram("input.mmd", "../outside.drawio")

    def test_cli_writes_editable_output_and_reports(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "input.mmd"
            source.write_text('flowchart LR\nA["Azure AKS"] --> B', encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "architecture_diagram_modernizer.cli", str(source),
                 "--output", str(root / "out.drawio"), "--report-html", str(root / "report.html"),
                 "--recognize-semantics"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            diagram = load_diagram(root / "out.drawio")
            self.assertEqual(len(diagram.edges), 1)
            self.assertEqual(diagram.nodes[0].classifications[0].value, "azure")
            self.assertTrue((root / "report.html").is_file())

    def test_existing_report_does_not_create_new_diagram(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "input.mmd"
            source.write_text("flowchart LR\nA --> B", encoding="utf-8")
            report = root / "report.md"
            report.write_text("original", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                save_results(modernize(load_diagram(source)), root / "output.drawio", report_md=report)
            self.assertFalse((root / "output.drawio").exists())
            self.assertEqual(report.read_text(encoding="utf-8"), "original")


if __name__ == "__main__":
    unittest.main()
