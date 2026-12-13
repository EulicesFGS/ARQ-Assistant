"""Evidence-backed semantic classification for explicitly labeled diagrams."""

from __future__ import annotations

import re

from .model import Classification, Diagram


_CLOUD_TERMS = {
    "azure": (
        "microsoft azure", "azure", "azure kubernetes service", "aks",
        "azure api management", "apim", "azure ai foundry", "azure openai",
        "application insights", "azure monitor", "entra id",
    ),
    "aws": (
        "amazon web services", "aws", "amazon eks", "eks", "amazon s3",
        "amazon api gateway", "dynamodb", "cloudwatch",
    ),
    "gcp": (
        "google cloud platform", "google cloud", "gcp", "google kubernetes engine",
        "gke", "cloud run", "bigquery", "vertex ai", "google cloud storage",
    ),
}

_CLOUD_SERVICES = {
    "azure": (
        ("azure kubernetes service", "Azure Kubernetes Service"),
        ("aks", "Azure Kubernetes Service"),
        ("azure api management", "Azure API Management"),
        ("apim", "Azure API Management"),
        ("azure ai foundry", "Azure AI Foundry"),
        ("azure openai", "Azure OpenAI"),
        ("application insights", "Application Insights"),
        ("azure monitor", "Azure Monitor"),
        ("entra id", "Microsoft Entra ID"),
        ("azure key vault", "Azure Key Vault"),
        ("key vault", "Azure Key Vault"),
        ("cosmos db", "Azure Cosmos DB"),
        ("azure functions", "Azure Functions"),
    ),
    "aws": (
        ("amazon elastic kubernetes service", "Amazon EKS"),
        ("amazon eks", "Amazon EKS"),
        ("aws eks", "Amazon EKS"),
        ("amazon elastic container service", "Amazon ECS"),
        ("amazon ecs", "Amazon ECS"),
        ("aws lambda", "AWS Lambda"),
        ("amazon lambda", "AWS Lambda"),
        ("amazon s3", "Amazon S3"),
        ("aws s3", "Amazon S3"),
        ("amazon api gateway", "Amazon API Gateway"),
        ("amazon dynamodb", "Amazon DynamoDB"),
        ("amazon cloudwatch", "Amazon CloudWatch"),
    ),
    "gcp": (
        ("google kubernetes engine", "Google Kubernetes Engine"),
        ("gke", "Google Kubernetes Engine"),
        ("google cloud run", "Google Cloud Run"),
        ("cloud run", "Google Cloud Run"),
        ("bigquery", "BigQuery"),
        ("vertex ai", "Vertex AI"),
        ("google cloud storage", "Google Cloud Storage"),
    ),
}

_C4_ROLES = {
    "person": ("person", "user", "actor"),
    "software-system": ("software system", "system"),
    "container": ("container",),
    "component": ("component",),
    "code": ("code",),
}


def _has_term(text: str, term: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text.casefold()) is not None


def _add_classification(
    classifications: list[Classification],
    category: str,
    value: str,
    confidence: float,
    evidence: list[str],
    *,
    proposed: bool = True,
) -> None:
    candidate = Classification(category, value, confidence, evidence, proposed)
    if candidate not in classifications:
        classifications.append(candidate)


def classify_semantics(diagram: Diagram) -> Diagram:
    """Attach proposed classifications only when labels provide explicit evidence."""
    diagram.validate()
    for node in diagram.nodes:
        label = node.label.casefold()
        for provider, terms in _CLOUD_TERMS.items():
            matches = [term for term in terms if _has_term(label, term)]
            if matches:
                _add_classification(
                    node.classifications, "cloud-provider", provider, 0.95,
                    [f"Label «{node.label}» contiene «{term}»." for term in matches],
                )
        for provider, services in _CLOUD_SERVICES.items():
            matches = [service for term, service in services if _has_term(label, term)]
            if matches and not any(
                item.category == "cloud-provider" and item.value == provider
                for item in node.classifications
            ):
                _add_classification(
                    node.classifications, "cloud-provider", provider, 0.95,
                    [f"Etiqueta «{node.label}» identifica un servicio de {provider.upper()}."],
                )
            for service in dict.fromkeys(matches):
                _add_classification(
                    node.classifications, "cloud-service", service, 0.95,
                    [f"Etiqueta «{node.label}» contiene el nombre o alias del servicio."],
                )

    labels = [node.label for node in diagram.nodes]
    all_text = "\n".join([diagram.name, *labels]).casefold()
    c4_marker = _has_term(all_text, "c4")
    if c4_marker:
        _add_classification(
            diagram.classifications, "architecture-pattern", "c4",
            0.95, ["El nombre del diagrama o una etiqueta contiene «C4»."],
        )
        for node in diagram.nodes:
            label = node.label.casefold()
            for role, terms in _C4_ROLES.items():
                matches = [term for term in terms if _has_term(label, term)]
                if matches:
                    _add_classification(
                        node.classifications, "c4-role", role, 0.85,
                        [f"Etiqueta «{node.label}» contiene «{term}»." for term in matches],
                    )

    alz_matches = [node.label for node in diagram.nodes
                   if _has_term(node.label, "azure landing zone")
                   or _has_term(node.label, "alz")]
    if alz_matches:
        _add_classification(
            diagram.classifications, "architecture-pattern", "azure-landing-zone",
            0.95, [f"Etiqueta explícita: «{label}»." for label in alz_matches],
        )

    foundry_labels = [label for label in labels if _has_term(label, "foundry")]
    agent_nodes = [node for node in diagram.nodes if _has_term(node.label, "agent")]
    model_nodes = [node for node in diagram.nodes
                   if _has_term(node.label, "llm") or _has_term(node.label, "model")]
    agent_ids = {node.id for node in agent_nodes}
    model_ids = {node.id for node in model_nodes}
    agent_model_edges = [
        edge for edge in diagram.edges
        if ((edge.source in agent_ids and edge.target in model_ids)
            or (edge.source in model_ids and edge.target in agent_ids))
    ]
    if foundry_labels and agent_nodes and model_nodes and agent_model_edges:
        _add_classification(
            diagram.classifications, "architecture-pattern", "foundry-agentic",
            0.9,
            [f"Foundry: «{foundry_labels[0]}»",
             f"Agente: «{agent_nodes[0].label}»", f"Modelo: «{model_nodes[0].label}»",
             f"Relación: {agent_model_edges[0].source} → {agent_model_edges[0].target}"],
        )

    organization_labels = [label for label in labels
                           if _has_term(label, "banco caja social")]
    cde_labels = [label for label in labels if _has_term(label, "cde")]
    if organization_labels and cde_labels:
        _add_classification(
            diagram.classifications, "named-solution", "banco-caja-social-cde",
            0.95,
            [f"Organización: «{organization_labels[0]}»", f"Referencia: «{cde_labels[0]}»"],
        )

    if diagram.source_format.casefold() == "archimate":
        _add_classification(
            diagram.classifications, "architecture-notation", "archimate-3.0",
            1.0, ["Formato de origen: ArchiMate Open Exchange 3.0."], proposed=False,
        )
        for node in diagram.nodes:
            if node.kind not in {"component", "container"}:
                _add_classification(
                    node.classifications, "archimate-element", node.kind, 1.0,
                    [f"Tipo del elemento importado: {node.kind}."], proposed=False,
                )
        for edge in diagram.edges:
            if edge.kind:
                _add_classification(
                    edge.classifications, "archimate-relationship", edge.kind, 1.0,
                    [f"Tipo de relación importada: {edge.kind}."], proposed=False,
                )

    diagram.validate()
    return diagram
