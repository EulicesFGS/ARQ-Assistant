class ContainerDetector:

    def detect(
            self,
            image,
            nodes):

        containers = []

        for node in nodes:

            area = (
                node.width *
                node.height
            )

            if area > 150000:

                containers.append(node)

        return containers