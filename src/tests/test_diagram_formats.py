"""Tests for editable architecture diagram conversion."""

import base64
import unittest
import urllib.parse
import zlib
from xml.etree import ElementTree as ET

from architecture_diagram_modernizer.drawio import read_drawio, write_drawio
from architecture_diagram_modernizer.importers import read_archimate, read_mermaid
from architecture_diagram_modernizer.model import Diagram, Edge, Node
from architecture_diagram_modernizer.service import modernize


class DiagramFormatsTests(unittest.TestCase):
    def test_existing_node_color_is_preserved_when_styling(self):
        diagram = Diagram("Example", [Node("n", "A", 0, 0, 10, 10, style="fillColor=#FF0000;")])
        modernize(diagram)
        self.assertIn("fillColor=#FF0000", diagram.nodes[0].style)
        self.assertNotIn("fillColor=#FFFFFF", diagram.nodes[0].style)

    def test_drawio_round_trip_preserves_nodes_relationships_and_points(self):
        source = Diagram("Example", [
            Node("group", "Group", 0, 0, 500, 300),
            Node("a", "A & B", 10, 20, 100, 50, parent="group"),
            Node("b", "B", 300, 20, 100, 50),
        ], [Edge("e", "a", "b", "calls", [(120, 45), (120, 80)], proposed=True)])
        output = write_drawio(source)
        ET.fromstring(output)
        result = read_drawio(output)
        self.assertEqual([node.label for node in result.nodes], ["Group", "A & B", "B"])
        self.assertEqual(result.nodes[1].parent, result.nodes[0].id)
        self.assertEqual((result.edges[0].source, result.edges[0].target),
                         (result.nodes[1].id, result.nodes[2].id))
        self.assertEqual(result.edges[0].points, [(120, 45), (120, 80)])
        self.assertTrue(result.edges[0].proposed)

    def test_mermaid_preserves_edge_labels_and_rejects_unsupported_syntax(self):
        diagram = read_mermaid('flowchart LR\nA["Canal"] -->|envía| B["API"]\nB --- C')
        self.assertEqual([node.label for node in diagram.nodes], ["Canal", "API", "C"])
        self.assertEqual((diagram.edges[0].source, diagram.edges[0].target, diagram.edges[0].label),
                         ("A", "B", "envía"))
        with self.assertRaises(ValueError):
            read_mermaid("sequenceDiagram\nAlice->>Bob: hello")
        with self.assertRaises(ValueError):
            read_mermaid("flowchart LR\nsubgraph X\nA --> B\nend")

    def test_archimate_import_preserves_view_and_relationship_types(self):
        xml = """<model xmlns="http://www.opengroup.org/xsd/archimate/3.0/"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
          <elements><element identifier="a" xsi:type="ApplicationComponent"><name>A</name></element>
          <element identifier="b" xsi:type="ApplicationService"><name>B</name></element></elements>
          <relationships><relationship identifier="r" xsi:type="Serving"><name>uses</name></relationship></relationships>
          <views><diagrams><view identifier="v"><name>Vista</name>
          <node identifier="n1" elementRef="a" x="5" y="6" w="90" h="50"/>
          <node identifier="n2" elementRef="b" x="200" y="6" w="90" h="50"/>
          <connection identifier="c" relationshipRef="r" source="n1" target="n2">
          <bendpoint x="150" y="20"/></connection>
          </view></diagrams></views></model>"""
        diagram = read_archimate(xml)
        self.assertEqual(diagram.nodes[0].kind, "ApplicationComponent")
        self.assertEqual((diagram.edges[0].source, diagram.edges[0].target,
                          diagram.edges[0].kind, diagram.edges[0].points),
                         ("n1", "n2", "Serving", [(150, 20)]))
        classified = modernize(diagram, recognize_semantics=True)
        self.assertIn(
            ("archimate-element", "ApplicationComponent"),
            [(item.category, item.value) for item in classified.nodes[0].classifications],
        )
        self.assertIn(
            ("archimate-relationship", "Serving"),
            [(item.category, item.value) for item in classified.edges[0].classifications],
        )
        self.assertEqual(read_drawio(write_drawio(classified)).edges[0].kind, "Serving")

    def test_multipage_drawio_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "single-page"):
            read_drawio("<mxfile><diagram/><diagram/></mxfile>")

    def test_compressed_drawio_page_is_imported(self):
        graph = ('<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
                 '<mxCell id="a" parent="1" vertex="1" value="API">'
                 '<mxGeometry x="1" y="2" width="100" height="50" as="geometry"/>'
                 '</mxCell></root></mxGraphModel>')
        compressor = zlib.compressobj(wbits=-15)
        payload = urllib.parse.quote(graph).encode("utf-8")
        encoded = base64.b64encode(compressor.compress(payload) + compressor.flush()).decode()
        result = read_drawio(f'<mxfile><diagram name="Compressed">{encoded}</diagram></mxfile>')
        self.assertEqual((result.name, result.nodes[0].label), ("Compressed", "API"))

    def test_raw_mxgraphmodel_remains_supported(self):
        graph = ('<mxGraphModel><root><mxCell id="0"/>'
                 '<mxCell id="1" parent="0"/></root></mxGraphModel>')

        self.assertEqual(read_drawio(graph).name, "Diagrama")

    def test_unsupported_relative_vertex_is_rejected(self):
        xml = ('<mxfile><diagram><mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
               '<mxCell id="a" parent="1" vertex="1"><mxGeometry relative="1"/></mxCell>'
               '</root></mxGraphModel></diagram></mxfile>')
        with self.assertRaisesRegex(ValueError, "geometry"):
            read_drawio(xml)


if __name__ == "__main__":
    unittest.main()
