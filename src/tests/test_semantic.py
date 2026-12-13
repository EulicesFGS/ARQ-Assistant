import unittest

from architecture_diagram_modernizer.drawio import read_drawio, write_drawio
from architecture_diagram_modernizer.model import Classification, Diagram, Edge, Node
from architecture_diagram_modernizer.semantic import classify_semantics
from architecture_diagram_modernizer.service import modernize, report_markdown


class SemanticClassificationTests(unittest.TestCase):
    def test_explicit_cloud_labels_are_proposals_and_ambiguous_names_are_ignored(self):
        diagram = Diagram("Multi-cloud", [
            Node("azure", "Azure API Management", 0, 0, 100, 50),
            Node("aws", "Amazon S3", 120, 0, 100, 50),
            Node("gcp", "Google Cloud Run", 240, 0, 100, 50),
            Node("container", "Container", 360, 0, 100, 50),
        ])

        modernize(diagram, recognize_semantics=True)

        classifications = {
            node.id: [(item.category, item.value, item.proposed) for item in node.classifications]
            for node in diagram.nodes
        }
        self.assertIn(("cloud-provider", "azure", True), classifications["azure"])
        self.assertIn(("cloud-provider", "aws", True), classifications["aws"])
        self.assertIn(("cloud-provider", "gcp", True), classifications["gcp"])
        self.assertIn(("cloud-service", "Azure API Management", True), classifications["azure"])
        self.assertIn(("cloud-service", "Amazon S3", True), classifications["aws"])
        self.assertIn(("cloud-service", "Google Cloud Run", True), classifications["gcp"])
        self.assertEqual(classifications["container"], [])
        self.assertTrue(all(node.classifications[0].evidence for node in diagram.nodes[:3]))

    def test_explicit_architecture_patterns_require_supporting_labels(self):
        diagram = Diagram("C4 component view", [
            Node("foundry", "Azure AI Foundry", 0, 0, 100, 50),
            Node("agent", "Agent 1", 120, 0, 100, 50),
            Node("model", "LLM", 240, 0, 100, 50),
            Node("alz", "Azure Landing Zone", 360, 0, 100, 50),
            Node("organization", "Banco Caja Social", 480, 0, 100, 50),
            Node("cde", "CDE", 600, 0, 100, 50),
        ], [Edge("agent-model", "agent", "model")])

        classify_semantics(diagram)

        diagram_patterns = {
            item.value for item in diagram.classifications
            if item.category == "architecture-pattern"
        }
        self.assertEqual(diagram_patterns, {"c4", "azure-landing-zone", "foundry-agentic"})
        self.assertIn(
            "banco-caja-social-cde",
            {item.value for item in diagram.classifications if item.category == "named-solution"},
        )
        self.assertTrue(all(item.proposed for item in diagram.classifications))

    def test_foundry_pattern_requires_a_link_between_agent_and_model(self):
        diagram = Diagram("Foundry", [
            Node("agent", "Agent", 0, 0, 100, 50),
            Node("model", "LLM", 200, 0, 100, 50),
        ])

        classify_semantics(diagram)

        self.assertNotIn(
            "foundry-agentic",
            {item.value for item in diagram.classifications},
        )

    def test_archimate_types_are_preserved_as_imported_not_proposed(self):
        diagram = Diagram("Archi view", [
            Node("app", "Application", 0, 0, 100, 50, kind="ApplicationComponent"),
            Node("service", "Service", 200, 0, 100, 50, kind="ApplicationService"),
        ], [Edge("serves", "app", "service", kind="Serving")], source_format="archimate")

        classify_semantics(diagram)

        self.assertIn(
            ("architecture-notation", "archimate-3.0", False),
            [(item.category, item.value, item.proposed) for item in diagram.classifications],
        )
        self.assertIn(
            ("archimate-element", "ApplicationComponent", False),
            [(item.category, item.value, item.proposed)
             for item in diagram.nodes[0].classifications],
        )
        self.assertIn(
            ("archimate-relationship", "Serving", False),
            [(item.category, item.value, item.proposed)
             for item in diagram.edges[0].classifications],
        )

    def test_drawio_round_trip_preserves_semantics_and_report_evidence(self):
        diagram = Diagram(
            "Azure",
            [Node(
                "api", "AKS", 0, 0, 100, 50,
                classifications=[Classification(
                    "cloud-provider", "azure", 0.95, ["label: AKS"],
                )],
            )],
            [Edge(
                "connects", "api", "api",
                classifications=[Classification(
                    "relationship-note", "self-link", 0.8, ["source model"],
                )],
            )],
            classifications=[Classification(
                "architecture-pattern", "azure-landing-zone", 0.95, ["label: ALZ"],
            )],
        )

        result = read_drawio(write_drawio(diagram))

        self.assertEqual(result.classifications, diagram.classifications)
        self.assertEqual(result.nodes[0].classifications, diagram.nodes[0].classifications)
        self.assertEqual(result.edges[0].classifications, diagram.edges[0].classifications)
        report = report_markdown(result)
        self.assertIn("Evidencia: label: AKS", report)
        self.assertIn("no representan reconocimiento visual de iconos", report)

    def test_recognition_is_idempotent(self):
        diagram = Diagram("Azure", [Node("api", "AKS", 0, 0, 100, 50)])

        classify_semantics(diagram)
        classifications_after_first_pass = list(diagram.nodes[0].classifications)
        classify_semantics(diagram)

        self.assertEqual(
            diagram.nodes[0].classifications,
            classifications_after_first_pass,
        )
        self.assertEqual(
            {(item.category, item.value) for item in classifications_after_first_pass},
            {("cloud-provider", "azure"), ("cloud-service", "Azure Kubernetes Service")},
        )


if __name__ == "__main__":
    unittest.main()
