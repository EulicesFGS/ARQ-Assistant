"""Command-line entrypoint for diagram conversion."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

from .coverage import evaluate
from .service import load_diagram, modernize, report_markdown, save_results


def main() -> int:
    parser = argparse.ArgumentParser(description="Moderniza diagramas de arquitectura a draw.io.")
    parser.add_argument("input", type=Path, help="PNG, JPG, Draw.io, ArchiMate Open Exchange o Mermaid.")
    parser.add_argument("--output", type=Path, required=True, help="Archivo draw.io nuevo.")
    parser.add_argument("--view", help="Identificador de vista ArchiMate.")
    parser.add_argument("--layout", choices=("preserve", "layers"), default="preserve",
                        help="Conservar posiciones de origen o sugerir capas visuales.")
    parser.add_argument("--no-ocr", action="store_true", help="Solo geometría; etiquetas pendientes.")
    parser.add_argument("--language", default="spa", help="Idioma OCR de Tesseract (por defecto spa).")
    parser.add_argument("--tesseract", help="Ruta del ejecutable de Tesseract.")
    parser.add_argument("--reference", type=Path, help="JSON anotado para medir cobertura y criterios v1.2.")
    parser.add_argument(
        "--recognize-semantics",
        action="store_true",
        help="Proponer clasificación desde etiquetas explícitas; no reconoce iconos visuales.",
    )
    parser.add_argument("--report-md", type=Path)
    parser.add_argument("--report-html", type=Path)
    args = parser.parse_args()
    try:
        diagram = modernize(load_diagram(args.input, view_id=args.view, ocr=not args.no_ocr,
                                         language=args.language, tesseract=args.tesseract),
                            layout=args.layout,
                            recognize_semantics=args.recognize_semantics)
        coverage = None
        if args.reference:
            if args.reference.stat().st_size > 20_000_000:
                raise ValueError("Reference exceeds the 20 MB limit.")
            coverage = evaluate(diagram, args.reference.read_text(encoding="utf-8-sig"))
        save_results(diagram, args.output, report_md=args.report_md,
                     report_html_path=args.report_html, coverage=coverage)
    except (OSError, RuntimeError, ValueError, ET.ParseError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(report_markdown(diagram, coverage))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
