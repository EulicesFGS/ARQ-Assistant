class FlowClassifier:

    def classify(
            self,
            nodes,
            edges):

        return {

            "type":
                "sequential",

            "depth":
                len(nodes)
        }