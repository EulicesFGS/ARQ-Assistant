"""Convert supported local inputs into an editable, reviewable diagram."""

from __future__ import annotations

import html
import os
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET

from .drawio import read_drawio, write_drawio
from .importers import read_archimate, read_mermaid
from .coverage import Coverage
from .layout import arrange_by_layers
from .model import Diagram
from .semantic import classify_semantics


def load_diagram(path: Path, *, view_id: str | None = None, ocr: bool = True,
                 language: str = "eng", tesseract: str | None = None) -> Diagram:
    if not path.is_file():
        raise FileNotFoundError(f"Input not found: {path}")
    if path.stat().st_size > 20_000_000:
        raise ValueError("Input exceeds the 20 MB limit.")
    suffix = path.suffix.casefold()
    if suffix in (".png", ".jpg", ".jpeg"):
        try:
            from .image import read_image
        except ModuleNotFoundError as error:
            if error.name not in ("cv2", "numpy"):
                raise
            raise RuntimeError("Image dependencies are missing; install the package with the image extra.") from error
        return read_image(path, ocr=ocr, language=language, tesseract=tesseract)
    if suffix not in (".mmd", ".mermaid", ".drawio", ".xml"):
        raise ValueError(f"Unsupported input extension: {suffix}")
    content = path.read_text(encoding="utf-8-sig")
    if suffix in (".mmd", ".mermaid"):
        return read_mermaid(content)
    root = ET.fromstring(content)
    if root.tag in ("mxfile", "mxGraphModel"):
        return read_drawio(content)
    return read_archimate(content, view_id)


def _update_style(style: str, values: dict[str, str]) -> str:
    parts = [part for part in style.split(";") if part]
    replaced = {part.split("=", 1)[0] for part in parts if "=" in part}
    parts.extend(f"{key}={value}" for key, value in values.items() if key not in replaced)
    return ";".join(parts) + ";"


def modernize(diagram: Diagram, *, layout: str = "preserve",
              recognize_semantics: bool = False) -> Diagram:
    """Apply a minimal visual theme without changing the model or edge semantics."""
    if recognize_semantics:
        classify_semantics(diagram)
    for node in diagram.nodes:
        if "image=" in node.style or "shape=image" in node.style:
            continue
        container = any(child.parent == node.id for child in diagram.nodes)
        node.style = _update_style(node.style, {
            "fillColor": "#E8F4FA" if container else "#FFFFFF",
            "strokeColor": "#6B9BB1",
            "fontColor": "#102A43",
        })
    if layout == "layers":
        arrange_by_layers(diagram)
    elif layout != "preserve":
        raise ValueError(f"Unsupported layout: {layout}")
    return diagram


def report_markdown(diagram: Diagram, coverage: Coverage | None = None) -> str:
    proposed = sum(edge.proposed for edge in diagram.edges)
    lines = [
        f"# Resultado: {diagram.name}",
        "",
        f"- Formato de origen: {diagram.source_format}",
        f"- Elementos detectados: {len(diagram.nodes)}",
        f"- Relaciones: {len(diagram.edges)}; propuestas pendientes: {proposed}",
        ("- Capas visuales propuestas: "
         + str(len({node.layer for node in diagram.nodes if node.layer}))),
        "- Cobertura: no calculada sin referencia anotada.",
        "",
        "## Advertencias",
    ]
    lines.extend(f"- {warning}" for warning in diagram.warnings)
    if not diagram.warnings:
        lines.append("- Ninguna.")
    lines.extend(["", "## Clasificaciones semánticas"])
    classifications = []
    for classification in diagram.classifications:
        classifications.append(("Diagrama", classification))
    for node in diagram.nodes:
        classifications.extend((f"Nodo {node.id}", item) for item in node.classifications)
    for edge in diagram.edges:
        classifications.extend((f"Relación {edge.id}", item) for item in edge.classifications)
    if classifications:
        lines.append(
            "- Las propuestas se basan en etiquetas explícitas; no representan reconocimiento "
            "visual de iconos ni validación de una arquitectura."
        )
        for subject, item in classifications:
            status = "propuesta" if item.proposed else "importada"
            evidence = "; ".join(item.evidence)
            lines.append(
                f"- {subject}: `{item.category}={item.value}` ({status}, "
                f"confianza {item.confidence:.0%}). Evidencia: {evidence}"
            )
    else:
        lines.append("- No se encontraron clasificaciones con evidencia suficiente.")
    if coverage is not None:
        lines.extend([
            "",
            "## Cobertura frente a la referencia anotada",
            f"- Nodos: precisión {coverage.node_precision:.1%}; "
            f"recall {coverage.node_recall:.1%}; F1 {coverage.node_f1:.1%}.",
            f"- Contenedores: precisión {coverage.container_precision:.1%}; "
            f"recall {coverage.container_recall:.1%}; F1 {coverage.container_f1:.1%}.",
            f"- Relaciones: precisión {coverage.edge_precision:.1%}; "
            f"recall {coverage.edge_recall:.1%}; F1 {coverage.edge_f1:.1%}.",
            f"- Coincidencias: {coverage.matched_nodes}/{coverage.expected_nodes} nodos y "
            f"{coverage.matched_edges}/{coverage.expected_edges} relaciones.",
        ])
        if coverage.arrow_accuracy is not None:
            lines.append(f"- Tipo y dirección de flecha: {coverage.arrow_accuracy:.1%}.")
        else:
            lines.append("- Tipo y dirección de flecha: no medibles; la referencia no incluye flechas dirigidas.")
        lines.extend([
            "- Umbrales v1.2: recall de nodos ≥90 %, recall de relaciones ≥85 %, "
            "F1 de contenedores ≥85 % y exactitud de flechas ≥90 %.",
            f"- Criterios de esta referencia: {'CUMPLIDOS' if coverage.accepted else 'NO CUMPLIDOS'}.",
        ])
    return "\n".join(lines) + "\n"


def report_html(diagram: Diagram, coverage: Coverage | None = None) -> str:
    diagram.validate()
    nodes = {node.id: node for node in diagram.nodes}
    absolute: dict[str, tuple[float, float, float, float]] = {}
    for node in diagram.nodes:
        x, y = node.x, node.y
        parent = node.parent
        while parent is not None:
            x0, y0, _, _ = absolute[parent]
            x += x0
            y += y0
            parent = nodes[parent].parent
        absolute[node.id] = (x, y, node.width, node.height)
    if absolute:
        min_x = min(bounds[0] for bounds in absolute.values())
        min_y = min(bounds[1] for bounds in absolute.values())
        max_x = max(bounds[0] + bounds[2] for bounds in absolute.values())
        max_y = max(bounds[1] + bounds[3] for bounds in absolute.values())
    else:
        min_x = min_y = 0
        max_x = max_y = 1
    width, height = max(max_x - min_x, 1), max(max_y - min_y, 1)
    shapes: list[str] = []
    for edge in diagram.edges:
        if edge.source not in absolute or edge.target not in absolute:
            continue
        sx, sy, sw, sh = absolute[edge.source]
        tx, ty, tw, th = absolute[edge.target]
        points = [(sx + sw / 2, sy + sh / 2), *edge.points, (tx + tw / 2, ty + th / 2)]
        serialized = " ".join(f"{x - min_x},{y - min_y}" for x, y in points)
        dash = ' stroke-dasharray="7 5"' if edge.proposed else ""
        color = "#D97706" if edge.proposed else "#546E7A"
        marker = ""
        if edge.kind == "arrow-open" or "endArrow=open" in edge.style:
            marker = ' marker-end="url(#arrow-open)"'
        elif edge.kind == "arrow-closed" or any(
            f"endArrow={shape}" in edge.style for shape in ("block", "classic", "triangle")
        ):
            marker = ' marker-end="url(#arrow-closed)"'
        shapes.append(
            f'<polyline points="{serialized}" fill="none" stroke="{color}" stroke-width="2"'
            f'{dash}{marker}/>'
        )
    for node in diagram.nodes:
        x, y, node_width, node_height = absolute[node.id]
        fill = "#E8F4FA" if node.kind == "container" else "#FFFFFF"
        shapes.append(
            f'<g><rect x="{x - min_x}" y="{y - min_y}" width="{node_width}" '
            f'height="{node_height}" rx="7" fill="{fill}" stroke="#6B9BB1"/>'
            f'<text x="{x - min_x + 8}" y="{y - min_y + 22}" '
            f'font-family="Segoe UI, sans-serif" font-size="13">{html.escape(node.label)}</text></g>'
        )
    markers = ('<defs><marker id="arrow-closed" viewBox="0 0 10 10" refX="9" refY="5" '
               'markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 '
               'L 10 5 L 0 10 z" fill="#546E7A"/></marker><marker id="arrow-open" '
               'viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
               'orient="auto-start-reverse"><path d="M 1 1 L 9 5 L 1 9" fill="none" '
               'stroke="#D97706" stroke-width="2"/></marker></defs>')
    svg = (f'<svg role="img" aria-label="{html.escape(diagram.name)}" '
           f'viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">'
           + markers + "".join(shapes) + "</svg>")
    return ("<!doctype html><html lang=\"es\"><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            "<title>Resultado de modernización</title><style>"
            "body{font-family:Segoe UI,sans-serif;color:#102A43;margin:2rem}"
            "svg{width:100%;height:auto;max-height:70vh}"
            "pre{white-space:pre-wrap;background:#f5f8fa;padding:1rem}</style><body>"
            f"<h1>{html.escape(diagram.name)}</h1>{svg}<h2>Informe de revisión</h2><pre>"
            + html.escape(report_markdown(diagram, coverage)) + "</pre></body></html>")


def save_results(diagram: Diagram, output: Path, *, report_md: Path | None = None,
                 report_html_path: Path | None = None,
                 coverage: Coverage | None = None) -> None:
    outputs = [(output, write_drawio(diagram))]
    if report_md is not None:
        outputs.append((report_md, report_markdown(diagram, coverage)))
    if report_html_path is not None:
        outputs.append((report_html_path, report_html(diagram, coverage)))
    paths = [path.resolve() for path, _ in outputs]
    if len(paths) != len(set(paths)):
        raise ValueError("Output and report paths must be different.")
    temporary: list[tuple[Path, Path]] = []
    published: list[Path] = []
    try:
        for path, content in outputs:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", newline="\n", prefix=f".{path.name}.",
                suffix=".tmp", dir=path.parent, delete=False,
            ) as destination:
                temp_path = Path(destination.name)
                destination.write(content)
                destination.flush()
                os.fsync(destination.fileno())
            temporary.append((temp_path, path))
        for temp_path, path in temporary:
            os.link(temp_path, path)
            published.append(path)
    except OSError:
        for path in published:
            matching_temp = next((temp for temp, target in temporary if target == path), None)
            if matching_temp is not None and matching_temp.exists() and os.path.samefile(path, matching_temp):
                path.unlink()
        raise
    finally:
        for temp_path, _ in temporary:
            temp_path.unlink(missing_ok=True)
