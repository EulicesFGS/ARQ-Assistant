import cv2
import numpy as np

from adm.models.architecture_models import Connector


class ConnectorDetector:

    def detect(
            self,
            image):

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        edges = cv2.Canny(
            gray,
            50,
            150
        )

        lines = cv2.HoughLinesP(
            edges,
            1,
            np.pi / 180,
            threshold=80,
            minLineLength=40,
            maxLineGap=10
        )

        connectors = []

        if lines is None:
            return connectors

        for idx, line in enumerate(lines):

            x1, y1, x2, y2 = line[0]

            connectors.append(

                Connector(
                    id=f"conn_{idx}",
                    start_x=x1,
                    start_y=y1,
                    end_x=x2,
                    end_y=y2
                )
            )

        return connectors