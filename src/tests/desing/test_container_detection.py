from architecture_diagram_modernizer.image import _contained


def test_container():
    assert _contained((20, 20, 30, 30), (0, 0, 100, 100))
    assert not _contained((90, 90, 30, 30), (0, 0, 100, 100))
