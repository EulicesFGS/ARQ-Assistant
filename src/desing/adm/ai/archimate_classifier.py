class ArchimateClassifier:

    def classify(
            self,
            node):

        value = node.label.lower()

        if "customer" in value:
            return "BusinessActor"

        if "api" in value:
            return "ApplicationInterface"

        if "backend" in value:
            return "ApplicationComponent"

        if "database" in value:
            return "TechnologyService"

        return "ApplicationComponent"