from architecture_diagram_modernizer.model import Diagram
from architecture_diagram_modernizer.service import report_markdown


def test_quality():
    assert "no calculada" in report_markdown(Diagram("Example"))
