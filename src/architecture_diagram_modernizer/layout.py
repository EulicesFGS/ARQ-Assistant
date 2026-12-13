"""Proposal-only left-to-right graph layering."""

from __future__ import annotations

from collections import defaultdict

from .model import Diagram


def arrange_by_layers(diagram: Diagram) -> Diagram:
    """Lay out directed relationships in proposed visual bands."""
    diagram.validate()
    nodes_by_parent: dict[str | None, list] = defaultdict(list)
    for node in diagram.nodes:
        nodes_by_parent[node.parent].append(node)
    node_map = {node.id: node for node in diagram.nodes}
    for parent, nodes in nodes_by_parent.items():
        ids = {node.id for node in nodes}
        outgoing: dict[str, set[str]] = {node_id: set() for node_id in ids}
        incoming: dict[str, set[str]] = {node_id: set() for node_id in ids}
        for edge in diagram.edges:
            if edge.source not in ids or edge.target not in ids:
                continue
            if edge.proposed and edge.kind not in {"arrow-open", "arrow-closed"}:
                continue
            outgoing[edge.source].add(edge.target)
            incoming[edge.target].add(edge.source)
        ready = sorted(node_id for node_id in ids if not incoming[node_id])
        levels = {node_id: 0 for node_id in ready}
        processed: set[str] = set()
        while ready:
            node_id = ready.pop(0)
            if node_id in processed:
                continue
            processed.add(node_id)
            for target in sorted(outgoing[node_id]):
                levels[target] = max(levels.get(target, 0), levels[node_id] + 1)
                incoming[target].discard(node_id)
                if not incoming[target] and target not in processed:
                    ready.append(target)
                    ready.sort()
        cyclic = ids - processed
        if cyclic:
            next_level = max(levels.values(), default=-1) + 1
            levels.update({node_id: next_level for node_id in cyclic})
            diagram.warnings.append(
                f"Relaciones cíclicas bajo {parent or 'el lienzo'}: "
                "su distribución por capas es una propuesta."
            )
        columns: dict[int, list[str]] = defaultdict(list)
        for node_id, level in levels.items():
            columns[level].append(node_id)
        for level, column in sorted(columns.items()):
            column.sort(key=lambda node_id: (
                node_map[node_id].y, node_map[node_id].x, node_id,
            ))
            for row, node_id in enumerate(column):
                node = node_map[node_id]
                node.x = 30 + level * 260
                node.y = 30 + row * 110
                node.layer = f"capa-{level + 1}"
                node.layer_proposed = True
    diagram.warnings.append(
        "La distribución por capas es una propuesta visual derivada de las relaciones dirigidas; "
        "no clasifica capas semánticas de arquitectura."
    )
    return diagram
