"""Conservative structural comparison for imported architecture diagrams."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Callable, Hashable, TypeVar

from .model import Diagram, Edge, Node

T = TypeVar("T")
K = TypeVar("K", bound=Hashable)


@dataclass(frozen=True)
class Difference:
    entity: str
    action: str
    identifier: str
    details: tuple[str, ...]


@dataclass(frozen=True)
class DiagramComparison:
    baseline_name: str
    candidate_name: str
    differences: tuple[Difference, ...]
    warnings: tuple[str, ...]

    @property
    def has_changes(self) -> bool:
        return bool(self.differences)


def _normalize(value: str) -> str:
    return " ".join(value.casefold().split())


def _node_signature(node: Node) -> tuple[str, str]:
    return _normalize(node.label), _normalize(node.kind)


def _group_by(items: list[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    groups: dict[K, list[T]] = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return groups


def _match_nodes(
    baseline: Diagram,
    candidate: Diagram,
    warnings: list[str],
) -> list[tuple[Node, Node]]:
    baseline_by_id = {node.id: node for node in baseline.nodes}
    candidate_by_id = {node.id: node for node in candidate.nodes}
    matched_baseline = set(baseline_by_id) & set(candidate_by_id)
    matched_candidate = set(matched_baseline)
    matches = [
        (baseline_by_id[identifier], candidate_by_id[identifier])
        for identifier in sorted(matched_baseline)
    ]

    remaining_baseline = [
        node for node in baseline.nodes if node.id not in matched_baseline
    ]
    remaining_candidate = [
        node for node in candidate.nodes if node.id not in matched_candidate
    ]
    baseline_groups = _group_by(remaining_baseline, _node_signature)
    candidate_groups = _group_by(remaining_candidate, _node_signature)
    for signature in sorted(set(baseline_groups) & set(candidate_groups)):
        old_nodes = baseline_groups[signature]
        new_nodes = candidate_groups[signature]
        if len(old_nodes) == len(new_nodes) == 1:
            matches.append((old_nodes[0], new_nodes[0]))
        else:
            warnings.append(
                f"Emparejamiento ambiguo de nodos para {signature[0]!r} "
                f"({len(old_nodes)} en base, {len(new_nodes)} en candidato); "
                "se informan como altas y bajas."
            )
    return matches


def _parent_token(node: Node, node_tokens: dict[str, str]) -> str | None:
    if node.parent is None:
        return None
    return node_tokens[node.parent]


def _display_node(node: Node) -> str:
    return f"{node.label!r} ({node.kind})"


def _edge_endpoints(
    edge: Edge,
    node_tokens: dict[str, str],
) -> tuple[str, str]:
    assert edge.source is not None and edge.target is not None
    return node_tokens[edge.source], node_tokens[edge.target]


def _edge_exact_signature(
    edge: Edge,
    node_tokens: dict[str, str],
) -> tuple[str, str, str, str]:
    source, target = _edge_endpoints(edge, node_tokens)
    return source, target, _normalize(edge.label), _normalize(edge.kind)


def _match_edges(
    baseline: Diagram,
    candidate: Diagram,
    baseline_tokens: dict[str, str],
    candidate_tokens: dict[str, str],
    warnings: list[str],
) -> list[tuple[Edge, Edge]]:
    baseline_by_id = {edge.id: edge for edge in baseline.edges}
    candidate_by_id = {edge.id: edge for edge in candidate.edges}
    stable_ids = set(baseline_by_id) & set(candidate_by_id)
    matches = [
        (baseline_by_id[identifier], candidate_by_id[identifier])
        for identifier in sorted(stable_ids)
    ]
    remaining_baseline = [
        edge for edge in baseline.edges if edge.id not in stable_ids
    ]
    remaining_candidate = [
        edge for edge in candidate.edges if edge.id not in stable_ids
    ]

    baseline_exact = _group_by(
        remaining_baseline,
        lambda edge: _edge_exact_signature(edge, baseline_tokens),
    )
    candidate_exact = _group_by(
        remaining_candidate,
        lambda edge: _edge_exact_signature(edge, candidate_tokens),
    )
    exact_baseline_ids: set[str] = set()
    exact_candidate_ids: set[str] = set()
    for signature in sorted(set(baseline_exact) & set(candidate_exact)):
        old_edges = sorted(baseline_exact[signature], key=lambda edge: edge.id)
        new_edges = sorted(candidate_exact[signature], key=lambda edge: edge.id)
        count = min(len(old_edges), len(new_edges))
        matches.extend(zip(old_edges[:count], new_edges[:count]))
        exact_baseline_ids.update(edge.id for edge in old_edges[:count])
        exact_candidate_ids.update(edge.id for edge in new_edges[:count])

    remaining_baseline = [
        edge for edge in remaining_baseline if edge.id not in exact_baseline_ids
    ]
    remaining_candidate = [
        edge for edge in remaining_candidate if edge.id not in exact_candidate_ids
    ]
    baseline_endpoints = _group_by(
        remaining_baseline,
        lambda edge: _edge_endpoints(edge, baseline_tokens),
    )
    candidate_endpoints = _group_by(
        remaining_candidate,
        lambda edge: _edge_endpoints(edge, candidate_tokens),
    )
    for endpoints in sorted(set(baseline_endpoints) & set(candidate_endpoints)):
        old_edges = baseline_endpoints[endpoints]
        new_edges = candidate_endpoints[endpoints]
        if len(old_edges) == len(new_edges) == 1:
            matches.append((old_edges[0], new_edges[0]))
        elif old_edges and new_edges:
            warnings.append(
                f"Emparejamiento ambiguo de relaciones entre {endpoints[0]!r} "
                f"y {endpoints[1]!r}; se informan como altas y bajas."
            )
    return matches


def compare_diagrams(baseline: Diagram, candidate: Diagram) -> DiagramComparison:
    """Compare graph structure while ignoring layout, visual style, and classifications."""
    baseline.validate()
    candidate.validate()
    warnings = [
        *(f"Base: {warning}" for warning in baseline.warnings),
        *(f"Candidato: {warning}" for warning in candidate.warnings),
    ]
    node_matches = _match_nodes(baseline, candidate, warnings)

    baseline_match_ids = {old.id for old, _ in node_matches}
    candidate_match_ids = {new.id for _, new in node_matches}
    baseline_tokens = {
        node.id: f"baseline:{node.id}" for node in baseline.nodes
    }
    candidate_tokens = {
        node.id: f"candidate:{node.id}" for node in candidate.nodes
    }
    for old, new in node_matches:
        token = f"matched:{old.id}"
        baseline_tokens[old.id] = token
        candidate_tokens[new.id] = token

    differences: list[Difference] = []
    for node in baseline.nodes:
        if node.id not in baseline_match_ids:
            differences.append(Difference("elemento", "eliminado", node.id, (_display_node(node),)))
    for node in candidate.nodes:
        if node.id not in candidate_match_ids:
            differences.append(Difference("elemento", "agregado", node.id, (_display_node(node),)))
    for old, new in node_matches:
        details: list[str] = []
        if _normalize(old.label) != _normalize(new.label):
            details.append(f"etiqueta: {old.label!r} → {new.label!r}")
        if old.kind != new.kind:
            details.append(f"tipo: {old.kind!r} → {new.kind!r}")
        old_parent = _parent_token(old, baseline_tokens)
        new_parent = _parent_token(new, candidate_tokens)
        if old_parent != new_parent:
            old_parent_node = next(
                (node for node in baseline.nodes if node.id == old.parent), None
            )
            new_parent_node = next(
                (node for node in candidate.nodes if node.id == new.parent), None
            )
            old_parent_label = old_parent_node.label if old_parent_node else "sin contenedor"
            new_parent_label = new_parent_node.label if new_parent_node else "sin contenedor"
            details.append(f"contenedor: {old_parent_label!r} → {new_parent_label!r}")
        if details:
            differences.append(Difference("elemento", "modificado", old.id, tuple(details)))

    edge_matches = _match_edges(
        baseline, candidate, baseline_tokens, candidate_tokens, warnings,
    )
    baseline_edge_ids = {old.id for old, _ in edge_matches}
    candidate_edge_ids = {new.id for _, new in edge_matches}
    for edge in baseline.edges:
        if edge.id not in baseline_edge_ids:
            differences.append(Difference(
                "relación", "eliminada", edge.id,
                (f"{edge.source} → {edge.target} {edge.label!r} ({edge.kind})",),
            ))
    for edge in candidate.edges:
        if edge.id not in candidate_edge_ids:
            differences.append(Difference(
                "relación", "agregada", edge.id,
                (f"{edge.source} → {edge.target} {edge.label!r} ({edge.kind})",),
            ))
    for old, new in edge_matches:
        details = []
        old_endpoints = _edge_endpoints(old, baseline_tokens)
        new_endpoints = _edge_endpoints(new, candidate_tokens)
        if old_endpoints != new_endpoints:
            details.append(
                f"extremos: {old.source} → {old.target} cambió a "
                f"{new.source} → {new.target}"
            )
        if old.label != new.label:
            details.append(f"etiqueta: {old.label!r} → {new.label!r}")
        if old.kind != new.kind:
            details.append(f"tipo: {old.kind!r} → {new.kind!r}")
        if details:
            differences.append(Difference("relación", "modificada", old.id, tuple(details)))

    differences.sort(key=lambda item: (item.entity, item.action, item.identifier))
    return DiagramComparison(
        baseline.name, candidate.name, tuple(differences), tuple(sorted(warnings)),
    )


def comparison_markdown(comparison: DiagramComparison) -> str:
    """Render a structural comparison as a reviewable Markdown report."""
    lines = [
        f"# Comparación: {comparison.baseline_name} → {comparison.candidate_name}",
        "",
        f"- Cambios detectados: {len(comparison.differences)}",
        "- Alcance: etiquetas, tipos, contención y relaciones dirigidas.",
        "- Excluye geometría, estilos visuales y clasificaciones semánticas propuestas.",
        "",
        "## Diferencias",
    ]
    if comparison.differences:
        for difference in comparison.differences:
            lines.append(
                f"- **{difference.action.capitalize()} {difference.entity}** "
                f"`{difference.identifier}`: {'; '.join(difference.details)}"
            )
    else:
        lines.append("- No se encontraron cambios estructurales.")
    lines.extend(["", "## Advertencias"])
    if comparison.warnings:
        lines.extend(f"- {warning}" for warning in comparison.warnings)
    else:
        lines.append("- Ninguna.")
    lines.extend([
        "",
        "Los elementos con nombres duplicados no se emparejan automáticamente. "
        "Revise el informe antes de tratarlo como una evaluación de impacto.",
    ])
    return "\n".join(lines) + "\n"
