class C4Classifier:

    def classify(
            self,
            node):

        text = node.label.lower()

        if "user" in text:
            return "Person"

        if "frontend" in text:
            return "Container"

        if "backend" in text:
            return "Container"

        if "database" in text:
            return "ContainerDb"

        return "Component"