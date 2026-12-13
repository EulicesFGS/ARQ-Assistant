class ArrowDetector:

    def detect_closed(
            self,
            image):

        pass

    def detect_open(
            self,
            image):

        pass

    def detect(
            self,
            image):

        return (

            self.detect_closed(
                image
            )

            +

            self.detect_open(
                image
            )

        )