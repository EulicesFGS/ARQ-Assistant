from uuid import uuid4


class DrawIoGenerator:

    def generate(
            self,
            nodes,
            edges):

        cells = []

        for node in nodes:

            cells.append(f"""

<mxCell
 id="{uuid4()}"
 value="{node.label}"
 vertex="1"
 parent="1">

<mxGeometry
 x="{node.x}"
 y="{node.y}"
 width="{node.width}"
 height="{node.height}"
 as="geometry"/>

</mxCell>

""")

        return f"""

<mxfile>

<diagram>

<mxGraphModel>

<root>

<mxCell id="0"/>

<mxCell
 id="1"
 parent="0"/>

{''.join(cells)}

</root>

</mxGraphModel>

</diagram>

</mxfile>

"""