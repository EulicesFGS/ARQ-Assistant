class ArchitectureReasoning:

    def interpret(
            self,
            nodes,
            edges):

        services = len(nodes)

        integrations = len(edges)

        return {

            "pattern":
                "microservices",

            "services":
                services,

            "integrations":
                integrations
        }