from architecture_diagram_modernizer.image import _route


def test_orthogonal_path():
    segments = [(10, 50, 100, 50), (100, 50, 100, 130), (100, 130, 220, 130)]
    assert _route(segments, (0, 30, 10, 40), (220, 110, 10, 40)) == [(100, 50), (100, 130)]
