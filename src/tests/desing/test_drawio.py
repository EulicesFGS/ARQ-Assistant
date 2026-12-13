from architecture_diagram_modernizer.drawio import read_drawio, write_drawio
from architecture_diagram_modernizer.model import Diagram


def test_drawio():
    assert read_drawio(write_drawio(Diagram("Example"))).nodes == []
