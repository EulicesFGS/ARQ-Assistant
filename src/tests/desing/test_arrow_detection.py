import cv2
import numpy as np

from architecture_diagram_modernizer.image import _arrow_at


def test_open_arrow():
    image = np.full((100, 100, 3), 255, dtype=np.uint8)
    cv2.line(image, (30, 45), (40, 50), (0, 0, 0), 2)
    cv2.line(image, (30, 55), (40, 50), (0, 0, 0), 2)
    assert _arrow_at(image, (40, 50)) == "open"


def test_closed_arrow():
    image = np.full((100, 100, 3), 255, dtype=np.uint8)
    cv2.fillPoly(image, [np.array([[40, 50], [30, 44], [30, 56]])], (0, 0, 0))
    assert _arrow_at(image, (40, 50)) == "closed"
