"""Import supported Mermaid and ArchiMate Open Exchange views."""

from __future__ import annotations

import re
from xml.etree import ElementTree as ET

from .model import Diagram, Edge, Node


_NODE = re.compile(r'^([A-Za-z_][\w-]*)(?:\["([^"]*)"\]|\[([^\[\]]*)\])?$')
_EDGE = re.compile(r'^(.*?)\s*(-->|---|-\.->)\s*(?:\|([^|]*)\|\s*)?(.*?)$')
_VIEW_NAMESPACE = "http://www.opengroup.org/xsd/archimate/3.0/"


def read_mermaid(content: str) -> Diagram:
    lines = [line.strip() for line in content.splitlines()
             if line.strip() and not line.lstrip().startswith("%%")]
    if not lines or not re.fullmatch(r"(flowchart|graph)\s+(TD|TB|BT|LR|RL)\s*;?", lines[0]):
        raise ValueError("Only Mermaid flowchart/graph declarations are supported.")
    direction = lines[0].rstrip(";").split()[1]
    diagram = Diagram(name="Mermaid", source_format="mermaid")
    nodes: dict[str, Node] = {}

    def parse_node(text: str) -> str:
        match = _NODE.fullmatch(text.strip())
        if match is None:
            raise ValueError(f"Unsupported Mermaid node: {text}")
        identifier = match.group(1)
        label = match.group(2) or match.group(3)
        if identifier not in nodes:
            index = len(nodes)
            x, y = ((index % 4) * 220, (index // 4) * 120)
            if direction in ("TD", "TB", "BT"):
                x, y = y, x
            nodes[identifier] = Node(identifier, label or identifier, x, y, 170, 70)
        elif label:
            if nodes[identifier].label not in (identifier, label):
                raise ValueError(f"Conflicting Mermaid labels for {identifier}.")
            nodes[identifier].label = label
        return identifier

    for line in lines[1:]:
        for statement in line.rstrip(";").split(";"):
            statement = statement.strip()
            if not statement:
                continue
            match = _EDGE.fullmatch(statement)
            if match:
                source, arrow, label, target = match.groups()
                source_id, target_id = parse_node(source), parse_node(target)
                style = "edgeStyle=orthogonalEdgeStyle;rounded=0;"
                style += "endArrow=none;" if arrow == "---" else "endArrow=block;"
                if arrow == "-.->":
                    style += "dashed=1;"
                diagram.edges.append(Edge(f"edge-{len(diagram.edges)}", source_id, target_id,
                                          label=label or "", style=style))
            else:
                parse_node(statement)
    if direction in ("BT", "RL"):
        for node in nodes.values():
            if direction == "BT":
                node.y = -node.y
            else:
                node.x = -node.x
    diagram.nodes.extend(nodes.values())
    diagram.validate()
    return diagram


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _name(element: ET.Element) -> str:
    return next((child.text or "" for child in element if _local(child.tag) == "name"), "")


def read_archimate(content: str, view_id: str | None = None) -> Diagram:
    root = ET.fromstring(content)
    if root.tag != f"{{{_VIEW_NAMESPACE}}}model":
        raise ValueError("Expected an ArchiMate 3.0 Open Exchange model.")
    elements = {
        element.get("identifier"): element
        for element in root.findall(f".//{{{_VIEW_NAMESPACE}}}elements/{{{_VIEW_NAMESPACE}}}element")
    }
    relationships = {
        element.get("identifier"): element
        for element in root.findall(f".//{{{_VIEW_NAMESPACE}}}relationships/{{{_VIEW_NAMESPACE}}}relationship")
    }
    views = root.findall(f".//{{{_VIEW_NAMESPACE}}}views/{{{_VIEW_NAMESPACE}}}diagrams/{{{_VIEW_NAMESPACE}}}view")
    if view_id is not None:
        views = [view for view in views if view.get("identifier") == view_id]
    if len(views) != 1:
        raise ValueError("Select exactly one ArchiMate view using its identifier.")
    view = views[0]
    diagram = Diagram(name=_name(view) or "ArchiMate", source_format="archimate")

    def add_node(element: ET.Element, parent: str | None = None) -> None:
        identifier = element.get("identifier")
        if not identifier:
            raise ValueError("ArchiMate view node has no identifier.")
        ref = element.get("elementRef")
        target = elements.get(ref) if ref else None
        if ref and target is None:
            raise ValueError(f"ArchiMate node {identifier} references an unknown element.")
        label = _name(element) or (_name(target) if target is not None else "")
        diagram.nodes.append(Node(
            id=identifier, label=label, x=float(element.get("x", "0")),
            y=float(element.get("y", "0")), width=float(element.get("w", "120")),
            height=float(element.get("h", "60")), parent=parent,
            kind=(target.get("{http://www.w3.org/2001/XMLSchema-instance}type", "component")
                  if target is not None else "container"),
        ))
        for child in element:
            if _local(child.tag) == "node":
                add_node(child, identifier)

    for child in view:
        if _local(child.tag) == "node":
            add_node(child)
        elif _local(child.tag) == "connection":
            identifier = child.get("identifier")
            if not identifier:
                raise ValueError("ArchiMate connection has no identifier.")
            reference = child.get("relationshipRef")
            relationship = relationships.get(reference) if reference else None
            if reference and relationship is None:
                raise ValueError(f"Unknown ArchiMate relationship: {reference}")
            points = [(float(point.get("x", "0")), float(point.get("y", "0")))
                      for point in child if _local(point.tag) == "bendpoint"]
            diagram.edges.append(Edge(
                identifier, child.get("source"), child.get("target"),
                label=_name(relationship) if relationship is not None else "",
                points=points,
                kind=(relationship.get("{http://www.w3.org/2001/XMLSchema-instance}type", "")
                      if relationship is not None else ""),
            ))
    diagram.validate()
    return diagram
