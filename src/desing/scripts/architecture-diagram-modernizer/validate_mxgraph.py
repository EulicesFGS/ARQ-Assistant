from lxml import etree


def validate(xml_content):

    etree.fromstring(
        xml_content.encode(
            "utf-8"
        )
    )

    return True