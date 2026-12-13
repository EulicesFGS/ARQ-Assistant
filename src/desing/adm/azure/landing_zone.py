class LandingZoneDetector:

    def detect(
            self,
            nodes):

        architecture = [

            n.label.lower()

            for n in nodes
        ]

        if (

            "apim" in architecture

            and

            "aks" in architecture

        ):

            return True

        return False