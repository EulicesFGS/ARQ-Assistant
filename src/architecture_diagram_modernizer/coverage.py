"""Reference-based precision and recall for reviewed image extractions."""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from typing import Any

from .model import Diagram, Node


@dataclass(frozen=True)
class Coverage:
    node_precision: float
    node_recall: float
    node_f1: float
    container_precision: float
    container_recall: float
    container_f1: float
    edge_precision: float
    edge_recall: float
    edge_f1: float
    arrow_accuracy: float | None
    accepted: bool
    expected_nodes: int
    expected_edges: int
    matched_nodes: int
    matched_edges: int


def _f1(precision: float, recall: float) -> float:
    return 2 * precision * recall / (precision + recall) if precision + recall else 0.0


def _arrow_kind(edge: Any) -> str:
    if edge.kind in {"arrow-open", "arrow-closed"}:
        return edge.kind.removeprefix("arrow-")
    if "endArrow=open" in edge.style:
        return "open"
    if any(f"endArrow={shape}" in edge.style for shape in ("block", "classic", "triangle")):
        return "closed"
    return "none"


def _ratio(numerator: int, denominator: int) -> float:
    return numerator / denominator if denominator else 1.0


def _absolute_box(node: Node, nodes: dict[str, Node]) -> tuple[float, float, float, float]:
    x, y = node.x, node.y
    parent = node.parent
    while parent is not None:
        ancestor = nodes[parent]
        x += ancestor.x
        y += ancestor.y
        parent = ancestor.parent
    return x, y, node.width, node.height


def _iou(first: tuple[float, float, float, float],
         second: tuple[float, float, float, float]) -> float:
    ax, ay, aw, ah = first
    bx, by, bw, bh = second
    intersection = max(0.0, min(ax + aw, bx + bw) - max(ax, bx)) * max(
        0.0, min(ay + ah, by + bh) - max(ay, by)
    )
    union = aw * ah + bw * bh - intersection
    return intersection / union if union else 0.0


def _required_reference(data: Any) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if not isinstance(data, dict) or set(data) - {"nodes", "edges"}:
        raise ValueError("Reference must contain only nodes and edges.")
    nodes, edges = data.get("nodes"), data.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise ValueError("Reference nodes and edges must be arrays.")
    identifiers: set[str] = set()
    for node in nodes:
        if not isinstance(node, dict) or not isinstance(node.get("id"), str):
            raise ValueError("Each reference node requires a string id.")
        if node["id"] in identifiers:
            raise ValueError(f"Duplicate reference node id: {node['id']}")
        identifiers.add(node["id"])
        box = node.get("bounds")
        if (not isinstance(box, list) or len(box) != 4
                or not all(isinstance(value, (int, float)) and math.isfinite(value) for value in box)
                or box[2] <= 0 or box[3] <= 0):
            raise ValueError(f"Node {node['id']} needs positive [x, y, width, height] bounds.")
        if node.get("kind", "component") not in {"component", "container"}:
            raise ValueError(f"Unsupported node kind in reference: {node['id']}")
    for edge in edges:
        if not isinstance(edge, dict) or edge.get("source") not in identifiers or edge.get("target") not in identifiers:
            raise ValueError("Each reference edge requires existing source and target node ids.")
        if edge.get("arrow", "none") not in {"none", "open", "closed"}:
            raise ValueError("Reference edge arrow must be none, open, or closed.")
    pairs = [(edge["source"], edge["target"]) for edge in edges]
    if len(pairs) != len(set(pairs)):
        raise ValueError("Reference edges must have unique source and target pairs.")
    return nodes, edges


def evaluate(diagram: Diagram, reference_json: str, *, iou_threshold: float = 0.5) -> Coverage:
    """Compare detected bounds and relationships against a JSON reference."""
    try:
        data = json.loads(reference_json)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid reference JSON: {error}") from error
    reference_nodes, reference_edges = _required_reference(data)
    if not 0 < iou_threshold <= 1:
        raise ValueError("IoU threshold must be between 0 and 1.")
    diagram.validate()
    detected_by_id = {node.id: node for node in diagram.nodes}
    detected_boxes = {node.id: _absolute_box(node, detected_by_id) for node in diagram.nodes}
    pairs: list[tuple[float, str, str]] = []
    for detected in diagram.nodes:
        for expected in reference_nodes:
            score = _iou(detected_boxes[detected.id], tuple(expected["bounds"]))
            if score >= iou_threshold:
                pairs.append((score, detected.id, expected["id"]))
    pairs.sort(reverse=True)
    detected_matches: dict[str, str] = {}
    expected_matches: dict[str, str] = {}
    for _, detected_id, expected_id in pairs:
        if detected_id not in detected_matches and expected_id not in expected_matches:
            detected_matches[detected_id] = expected_id
            expected_matches[expected_id] = detected_id

    def counts(detected_ids: set[str], expected_ids: set[str]) -> tuple[float, float, float, int]:
        matched = sum(identifier in detected_matches for identifier in detected_ids)
        precision = _ratio(matched, len(detected_ids))
        recall = _ratio(matched, len(expected_ids))
        return precision, recall, _f1(precision, recall), matched

    p_nodes, r_nodes, f_nodes, matched_nodes = counts(
        set(detected_by_id), {node["id"] for node in reference_nodes}
    )
    detected_containers = {node.id for node in diagram.nodes if node.kind == "container"}
    expected_containers = {
        node["id"] for node in reference_nodes if node.get("kind", "component") == "container"
    }
    expected_nodes_by_id = {node["id"]: node for node in reference_nodes}
    matched_containers = sum(
        node_id in detected_matches
        and expected_nodes_by_id[detected_matches[node_id]].get("kind", "component") == "container"
        for node_id in detected_containers
    )
    p_containers = _ratio(matched_containers, len(detected_containers))
    r_containers = _ratio(matched_containers, len(expected_containers))
    f_containers = _f1(p_containers, r_containers)
    expected_edge_map = {(edge["source"], edge["target"]): edge for edge in reference_edges}
    matched_edge_ids: set[str] = set()
    matched_expected_edges: set[tuple[str, str]] = set()
    arrow_matches = 0
    arrow_count = 0
    for edge in diagram.edges:
        if edge.source not in detected_matches or edge.target not in detected_matches:
            continue
        source, target = detected_matches[edge.source], detected_matches[edge.target]
        expected = expected_edge_map.get((source, target))
        if expected is None:
            expected = expected_edge_map.get((target, source))
            if expected is not None and expected.get("arrow", "none") != "none":
                continue
        if expected is None:
            continue
        expected_key = (source, target)
        if expected_key not in expected_edge_map:
            expected_key = (target, source)
        if expected_key in matched_expected_edges:
            continue
        matched_expected_edges.add(expected_key)
        matched_edge_ids.add(edge.id)
        expected_arrow = expected.get("arrow", "none")
        if expected_arrow != "none":
            arrow_count += 1
            actual_arrow = _arrow_kind(edge)
            arrow_matches += actual_arrow == expected_arrow
    p_edges = _ratio(len(matched_edge_ids), len(diagram.edges))
    r_edges = _ratio(len(matched_expected_edges), len(reference_edges))
    expected_arrow_count = sum(edge.get("arrow", "none") != "none" for edge in reference_edges)
    arrow_accuracy = arrow_matches / expected_arrow_count if expected_arrow_count else None
    accepted = (
        r_nodes >= 0.90
        and r_edges >= 0.85
        and f_containers >= 0.85
        and arrow_accuracy is not None
        and arrow_accuracy >= 0.90
    )
    return Coverage(
        p_nodes, r_nodes, f_nodes, p_containers, r_containers, f_containers,
        p_edges, r_edges, _f1(p_edges, r_edges), arrow_accuracy,
        accepted,
        len(reference_nodes), len(reference_edges), matched_nodes, len(matched_edge_ids),
    )
