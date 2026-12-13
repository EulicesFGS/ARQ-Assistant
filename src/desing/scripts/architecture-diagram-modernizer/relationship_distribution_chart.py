def relationship_distribution_chart(
        edges):

    counts = {}

    for edge in edges:

        counts[
            edge.relationship
        ] = (

            counts.get(
                edge.relationship,
                0
            ) + 1
        )