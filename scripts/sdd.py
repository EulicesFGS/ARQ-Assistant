"""Command-line entrypoint for canonical SDD tooling."""

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from mcp_architect.services.sdd_tooling import main


if __name__ == "__main__":
    raise SystemExit(main())
