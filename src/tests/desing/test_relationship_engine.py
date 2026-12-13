from architecture_diagram_modernizer.importers import read_mermaid


def test_relationship():
    diagram = read_mermaid("flowchart LR\nA --> B")
    assert len(diagram.edges) == 1
    assert (diagram.edges[0].source, diagram.edges[0].target) == ("A", "B")
