import json
import os
from pathlib import Path

import pytest

from architecture_diagram_modernizer.coverage import evaluate
from architecture_diagram_modernizer.image import read_image


REFERENCE = Path(__file__).parent / "fixtures" / "architecture-diagram-v12-reference.json"


def test_reference_image_meets_v12_acceptance_thresholds():
    image_path = os.environ.get("ARQ_V12_REFERENCE_IMAGE")
    if not image_path:
        pytest.skip("Set ARQ_V12_REFERENCE_IMAGE to run the annotated reference-image gate.")

    diagram = read_image(Path(image_path), ocr=False)
    coverage = evaluate(diagram, REFERENCE.read_text(encoding="utf-8"))

    assert coverage.accepted, (
        f"v1.2 thresholds not met: node recall={coverage.node_recall:.1%}, "
        f"edge recall={coverage.edge_recall:.1%} "
        f"({coverage.matched_edges}/{coverage.expected_edges}), "
        f"edge precision={coverage.edge_precision:.1%}, "
        f"container F1={coverage.container_f1:.1%}, "
        f"arrow accuracy={coverage.arrow_accuracy!s}"
    )
