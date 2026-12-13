from adm.models.architecture_models import (
    ArchitectureEdge
)


class RelationshipInferenceEngine:

    def infer(
            self,
            paths):

        relationships = []

        for path in paths:

            if not path.source_node:
                continue

            if not path.target_node:
                continue

            relationships.append(

                ArchitectureEdge(

                    source=path.source_node,

                    target=path.target_node,

                    relationship="flow"

                    if path.arrow_detected

                    else "association"
                )
            )

        return relationships