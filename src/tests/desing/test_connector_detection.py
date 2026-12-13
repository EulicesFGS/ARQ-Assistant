from architecture_diagram_modernizer.image import _connector_groups


def test_connector_creation():
    segments = [(10, 10, 50, 10), (50, 10, 50, 50), (100, 100, 150, 100)]
    assert sorted(map(len, _connector_groups(segments))) == [1, 2]
