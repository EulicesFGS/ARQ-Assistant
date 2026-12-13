import cv2
import pytesseract


def extract_components(
        image_path):

    image = cv2.imread(
        image_path
    )

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    text = pytesseract.image_to_string(
        gray
    )

    return {

        "raw_text": text
    }


if __name__ == "__main__":

    import sys

    result = extract_components(
        sys.argv[1]
    )

    print(result)