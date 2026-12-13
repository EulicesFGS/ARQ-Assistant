import json

import pytest

from architecture_diagram_modernizer.coverage import evaluate
from architecture_diagram_modernizer.layout import arrange_by_layers
from architecture_diagram_modernizer.model import Diagram, Edge, Node
from architecture_diagram_modernizer.service import report_html, report_markdown


def test_reference_reports_precision_recall_and_v12_acceptance():
    diagram = Diagram("Reference", [
        Node("candidate-a", "A", 31, 61, 118, 78),
        Node("candidate-b", "B", 341, 61, 118, 78),
    ], [Edge("candidate-edge", "candidate-a", "candidate-b", kind="arrow-closed")])
    reference = {
        "nodes": [
            {"id": "a", "bounds": [30, 60, 120, 80]},
            {"id": "b", "bounds": [340, 60, 120, 80]},
        ],
        "edges": [{"source": "a", "target": "b", "arrow": "closed"}],
    }
    coverage = evaluate(diagram, json.dumps(reference))
    assert coverage.node_recall == 1
    assert coverage.edge_recall == 1
    assert coverage.arrow_accuracy == 1
    assert coverage.accepted
    report = report_markdown(diagram, coverage)
    assert "CUMPLIDOS" in report
    assert "<svg" in report_html(diagram, coverage)  # The HTML has a real SVG; the Markdown doesn't.


def test_layers_are_explicit_proposals_and_cycles_are_reported():
    diagram = Diagram("Cycle", [
        Node("a", "A", 0, 0, 100, 40),
        Node("b", "B", 0, 80, 100, 40),
        Node("orphan", "Orphan", 0, 160, 100, 40),
    ], [
        Edge("ab", "a", "b"),
        Edge("ba", "b", "a"),
    ])
    arrange_by_layers(diagram)
    assert all(node.layer_proposed for node in diagram.nodes)
    assert all(node.layer for node in diagram.nodes)
    assert any("cíclicas" in warning for warning in diagram.warnings)


def test_reference_rejects_duplicate_endpoint_pairs():
    diagram = Diagram("Duplicate reference", [
        Node("a", "A", 0, 0, 100, 50),
        Node("b", "B", 200, 0, 100, 50),
    ])
    reference = {
        "nodes": [
            {"id": "a", "bounds": [0, 0, 100, 50]},
            {"id": "b", "bounds": [200, 0, 100, 50]},
        ],
        "edges": [
            {"source": "a", "target": "b", "arrow": "none"},
            {"source": "a", "target": "b", "arrow": "closed"},
        ],
    }
    with pytest.raises(ValueError, match="unique source and target"):
        evaluate(diagram, json.dumps(reference))

