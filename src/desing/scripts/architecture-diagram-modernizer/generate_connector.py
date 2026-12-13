def generate_connector(
        edge):

    return f"""

<mxCell
 edge="1"
 source="{edge.source}"
 target="{edge.target}"
 parent="1"

 style="edgeStyle=orthogonalEdgeStyle;
        rounded=1;
        endArrow=block;">

<mxGeometry
 relative="1"
 as="geometry"/>

</mxCell>

"""