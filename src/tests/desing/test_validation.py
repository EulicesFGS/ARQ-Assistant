import pytest

from architecture_diagram_modernizer.drawio import read_drawio


def test_validation():
    with pytest.raises(ValueError):
        read_drawio("<mxfile><diagram/></mxfile>")
