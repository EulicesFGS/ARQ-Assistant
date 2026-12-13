"""Intermediate diagram model shared by importers and exporters."""

from __future__ import annotations

from dataclasses import dataclass, field
import math


@dataclass
class Classification:
    category: str
    value: str
    confidence: float
    evidence: list[str] = field(default_factory=list)
    proposed: bool = True


@dataclass
class Node:
    id: str
    label: str
    x: float
    y: float
    width: float
    height: float
    parent: str | None = None
    style: str = ""
    kind: str = "component"
    layer: str | None = None
    layer_proposed: bool = False
    classifications: list[Classification] = field(default_factory=list)


@dataclass
class Edge:
    id: str
    source: str | None
    target: str | None
    label: str = ""
    points: list[tuple[float, float]] = field(default_factory=list)
    style: str = ""
    proposed: bool = False
    kind: str = ""
    classifications: list[Classification] = field(default_factory=list)


@dataclass
class Diagram:
    name: str
    nodes: list[Node] = field(default_factory=list)
    edges: list[Edge] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    source_format: str = ""
    classifications: list[Classification] = field(default_factory=list)

    def validate(self) -> None:
        identifiers = [node.id for node in self.nodes]
        identifiers.extend(edge.id for edge in self.edges)
        if len(identifiers) != len(set(identifiers)) or any(not item for item in identifiers):
            raise ValueError("Diagram contains duplicate or empty identifiers.")
        node_ids = {node.id for node in self.nodes}
        parents = {node.id: node.parent for node in self.nodes}
        for node in self.nodes:
            if not all(math.isfinite(value) for value in (node.x, node.y, node.width, node.height)):
                raise ValueError(f"Node {node.id} has non-finite geometry.")
            if node.width < 0 or node.height < 0:
                raise ValueError(f"Node {node.id} has a negative size.")
            _validate_classifications(node.classifications, f"node {node.id}")
            if node.parent is not None and node.parent not in node_ids:
                raise ValueError(f"Node {node.id} has an unknown parent.")
            ancestors = {node.id}
            parent = node.parent
            while parent is not None:
                if parent in ancestors:
                    raise ValueError(f"Node {node.id} has a circular parent hierarchy.")
                ancestors.add(parent)
                parent = parents.get(parent)
        for edge in self.edges:
            if any(not math.isfinite(x) or not math.isfinite(y) for x, y in edge.points):
                raise ValueError(f"Edge {edge.id} has non-finite geometry.")
            _validate_classifications(edge.classifications, f"edge {edge.id}")
            if edge.source is None or edge.target is None:
                raise ValueError(f"Edge {edge.id} is missing a source or target.")
            for endpoint in (edge.source, edge.target):
                if endpoint is not None and endpoint not in node_ids:
                    raise ValueError(f"Edge {edge.id} references an unknown node: {endpoint}")
        _validate_classifications(self.classifications, "diagram")


def _validate_classifications(classifications: list[Classification], subject: str) -> None:
    for classification in classifications:
        if (not isinstance(classification.category, str) or not classification.category.strip()
                or not isinstance(classification.value, str) or not classification.value.strip()):
            raise ValueError(f"{subject} has a classification with an empty category or value.")
        if (isinstance(classification.confidence, bool)
                or not isinstance(classification.confidence, (int, float))
                or not math.isfinite(classification.confidence)
                or not 0 <= classification.confidence <= 1):
            raise ValueError(f"{subject} has a classification with invalid confidence.")
        if not isinstance(classification.proposed, bool):
            raise ValueError(f"{subject} has a classification with invalid proposal status.")
        if (not isinstance(classification.evidence, list) or not classification.evidence
                or any(not isinstance(item, str) or not item.strip()
                       for item in classification.evidence)):
            raise ValueError(f"{subject} has a classification without evidence.")
