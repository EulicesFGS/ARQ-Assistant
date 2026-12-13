"""CLI for comparing the structure of two architecture diagrams."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

from .comparison import compare_diagrams, comparison_markdown
from .model import Diagram
from .service import load_diagram


_GRAPH_FORMATS = {".drawio", ".mmd", ".mermaid", ".xml"}


def _load_graph(path: Path) -> Diagram:
    if path.suffix.casefold() not in _GRAPH_FORMATS:
        raise ValueError(
            "Comparison accepts Draw.io, ArchiMate Open Exchange, and Mermaid files; "
            "image inputs require reviewed extraction first."
        )
    return load_diagram(path)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compara estructuralmente dos diagramas de arquitectura."
    )
    parser.add_argument("baseline", type=Path, help="Diagrama base.")
    parser.add_argument("candidate", type=Path, help="Diagrama candidato.")
    args = parser.parse_args()
    try:
        comparison = compare_diagrams(
            _load_graph(args.baseline),
            _load_graph(args.candidate),
        )
        sys.stdout.write(comparison_markdown(comparison))
    except (OSError, RuntimeError, ValueError, ET.ParseError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
