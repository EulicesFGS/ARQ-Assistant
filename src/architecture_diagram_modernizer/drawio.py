"""Import and export a single-page draw.io diagram."""

from __future__ import annotations

import base64
import binascii
import json
import urllib.parse
import zlib
from xml.etree import ElementTree as ET

from .model import Classification, Diagram, Edge, Node


def _number(element: ET.Element | None, name: str, default: float = 0) -> float:
    return float(element.get(name, str(default))) if element is not None else default


def _read_classifications(value: str | None, subject: str) -> list[Classification]:
    if value is None:
        return []
    try:
        data = json.loads(value)
        if not isinstance(data, list):
            raise ValueError("classification metadata must be an array")
        return [Classification(**item) for item in data]
    except (json.JSONDecodeError, TypeError, KeyError) as error:
        raise ValueError(f"Invalid semantic classification metadata on {subject}.") from error


def _classification_attribute(classifications: list[Classification]) -> str | None:
    if not classifications:
        return None
    return json.dumps(
        [classification.__dict__ for classification in classifications],
        ensure_ascii=False,
        separators=(",", ":"),
    )


def read_drawio(content: str) -> Diagram:
    root = ET.fromstring(content)
    diagram_classifications: str | None = None
    if root.tag == "mxfile":
        pages = root.findall("diagram")
        if len(pages) != 1:
            raise ValueError("Only single-page draw.io documents are supported.")
        page = pages[0]
        diagram_classifications = page.get("architectureClassifications")
        name = page.get("name", "Diagrama")
        graph = page.find("mxGraphModel")
        if graph is None:
            if not page.text or not page.text.strip():
                raise ValueError("The draw.io page is empty.")
            try:
                compressed = base64.b64decode(page.text.strip(), validate=True)
                inflater = zlib.decompressobj(-15)
                data = inflater.decompress(compressed, 10_000_001)
                if len(data) > 10_000_000 or inflater.unconsumed_tail or not inflater.eof:
                    raise ValueError("Compressed draw.io page is incomplete or too large.")
                graph = ET.fromstring(urllib.parse.unquote(data.decode("utf-8")))
            except (binascii.Error, zlib.error, UnicodeError) as error:
                raise ValueError("Invalid compressed draw.io page.") from error
    elif root.tag == "mxGraphModel":
        name = "Diagrama"
        graph = root
    else:
        raise ValueError("Expected an mxfile or mxGraphModel document.")
    cells_root = graph.find("root")
    if cells_root is None:
        raise ValueError("draw.io graph has no root.")
    cells = cells_root.findall("mxCell")
    if len(cells) != len(list(cells_root)):
        raise ValueError("draw.io object-wrapped cells are not supported.")
    layer_ids = {cell.get("id") for cell in cells if cell.get("parent") == "0"}
    if len(layer_ids) != 1 or None in layer_ids:
        raise ValueError("Only draw.io documents with one layer are supported.")
    vertex_ids = {cell.get("id") for cell in cells if cell.get("vertex") == "1"}
    diagram = Diagram(
        name=name,
        source_format="drawio",
        classifications=_read_classifications(diagram_classifications, "diagram"),
    )
    for cell in cells:
        cell_id = cell.get("id")
        if cell.get("vertex") != "1" and cell.get("edge") != "1":
            continue
        if not cell_id:
            raise ValueError("draw.io cell is missing its id.")
        geometry = cell.find("mxGeometry")
        parent = cell.get("parent")
        if cell.get("vertex") == "1":
            if parent not in vertex_ids and parent not in layer_ids:
                raise ValueError(f"Unsupported parent for draw.io vertex {cell_id}.")
            if geometry is not None and (geometry.get("relative") == "1" or len(geometry)):
                raise ValueError(f"Unsupported draw.io vertex geometry: {cell_id}.")
            node = Node(
                id=cell_id, label=cell.get("value", ""),
                x=_number(geometry, "x"), y=_number(geometry, "y"),
                width=_number(geometry, "width"), height=_number(geometry, "height"),
                parent=parent if parent in vertex_ids else None,
                style=cell.get("style", ""),
                kind=cell.get("architectureType", "component"),
                layer=cell.get("architectureLayer"),
                layer_proposed=cell.get("architectureLayerStatus") == "proposed",
                classifications=_read_classifications(
                    cell.get("architectureClassifications"), f"node {cell_id}",
                ),
            )
            diagram.nodes.append(node)
        else:
            if parent not in vertex_ids and parent not in layer_ids:
                raise ValueError(f"Unsupported parent for draw.io edge {cell_id}.")
            if parent in vertex_ids:
                raise ValueError(f"Nested draw.io edge {cell_id} is not supported.")
            points: list[tuple[float, float]] = []
            if geometry is not None:
                if geometry.get("x") is not None or geometry.get("y") is not None:
                    raise ValueError(f"Edge label offsets are not supported: {cell_id}.")
                if any(child.tag != "Array" or child.get("as") != "points" for child in geometry):
                    raise ValueError(f"Unsupported draw.io edge geometry: {cell_id}.")
                for point in geometry.findall("./Array[@as='points']/mxPoint"):
                    points.append((_number(point, "x"), _number(point, "y")))
            source, target = cell.get("source"), cell.get("target")
            if source not in vertex_ids or target not in vertex_ids:
                raise ValueError(f"draw.io edge {cell_id} has an unresolved endpoint.")
            edge = Edge(
                id=cell_id, source=source, target=target, label=cell.get("value", ""),
                points=points, style=cell.get("style", ""),
                proposed=cell.get("architectureStatus") == "proposed",
                kind=cell.get("architectureType", ""),
                classifications=_read_classifications(
                    cell.get("architectureClassifications"), f"edge {cell_id}",
                ),
            )
            diagram.edges.append(edge)
    diagram.validate()
    return diagram


def write_drawio(diagram: Diagram) -> str:
    diagram.validate()
    mxfile = ET.Element("mxfile", {"host": "app.diagrams.net"})
    page_attributes = {"name": diagram.name}
    page_classifications = _classification_attribute(diagram.classifications)
    if page_classifications is not None:
        page_attributes["architectureClassifications"] = page_classifications
    page = ET.SubElement(mxfile, "diagram", page_attributes)
    graph = ET.SubElement(page, "mxGraphModel")
    root = ET.SubElement(graph, "root")
    ET.SubElement(root, "mxCell", {"id": "0"})
    ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})
    children: dict[str, list[Node]] = {}
    roots: list[Node] = []
    for node in diagram.nodes:
        if node.parent is None:
            roots.append(node)
        else:
            children.setdefault(node.parent, []).append(node)
    ordered_nodes: list[Node] = []

    def append_tree(node: Node) -> None:
        ordered_nodes.append(node)
        for child in children.get(node.id, []):
            append_tree(child)

    for node in roots:
        append_tree(node)

    mapping = {node.id: f"node-{index}" for index, node in enumerate(ordered_nodes)}
    for node in ordered_nodes:
        style = node.style or (
            "rounded=1;whiteSpace=wrap;html=0;fillColor=#E1F5FE;"
            "strokeColor=#546E7A;fontColor=#102A43;"
        )
        cell = ET.SubElement(root, "mxCell", {
            "id": mapping[node.id], "value": node.label, "style": style,
            "vertex": "1", "parent": mapping[node.parent] if node.parent else "1",
            "architectureType": node.kind,
        })
        node_classifications = _classification_attribute(node.classifications)
        if node_classifications is not None:
            cell.set("architectureClassifications", node_classifications)
        if node.layer:
            cell.set("architectureLayer", node.layer)
        if node.layer_proposed:
            cell.set("architectureLayerStatus", "proposed")
        ET.SubElement(cell, "mxGeometry", {
            "x": str(node.x), "y": str(node.y), "width": str(node.width),
            "height": str(node.height), "as": "geometry",
        })
    for index, edge in enumerate(diagram.edges):
        style = edge.style or "edgeStyle=orthogonalEdgeStyle;rounded=0;endArrow=block;"
        if edge.proposed:
            style += "dashed=1;strokeColor=#D97706;"
        attributes = {
            "id": f"edge-{index}", "value": edge.label, "style": style,
            "edge": "1", "parent": "1",
        }
        if edge.kind:
            attributes["architectureType"] = edge.kind
        if edge.proposed:
            attributes["architectureStatus"] = "proposed"
        edge_classifications = _classification_attribute(edge.classifications)
        if edge_classifications is not None:
            attributes["architectureClassifications"] = edge_classifications
        if edge.source is not None:
            attributes["source"] = mapping[edge.source]
        if edge.target is not None:
            attributes["target"] = mapping[edge.target]
        cell = ET.SubElement(root, "mxCell", attributes)
        geometry = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
        if edge.points:
            array = ET.SubElement(geometry, "Array", {"as": "points"})
            for x, y in edge.points:
                ET.SubElement(array, "mxPoint", {"x": str(x), "y": str(y)})
    return ET.tostring(mxfile, encoding="unicode", xml_declaration=True)
