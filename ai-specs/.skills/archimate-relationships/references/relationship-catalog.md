# ArchiMate 3.1 relationship catalog

This summary follows the categories in the project reference cards. Use the most specific relationship supported by evidence; it is not a full endpoint-compatibility matrix.

## Structural relationships

- **Composition**: strong whole-part relationship; the part belongs to the composite.
- **Aggregation**: whole-part grouping where the part can exist independently of the whole.
- **Assignment**: links an active structure element to behavior it performs, or a role to an actor.
- **Realization**: indicates that a more concrete element implements or realizes a more abstract one.

## Dependency relationships

- **Serving**: a source element provides functionality to another element; preserve the direction shown by the notation.
- **Access**: behavior reads, writes, or otherwise uses a passive structure element.
- **Influence**: one motivational element affects another; label the effect when known.
- **Association**: generic relationship when no more specific relationship is supported.

## Dynamic relationships

- **Triggering**: temporal or causal ordering between behavior elements or events.
- **Flow**: transfer of information, value, or another specified item between behaviors.

## Other relationship

- **Specialization**: one element is a more specific kind of another.

## Relationship connector

- **Junction**: connects relationship paths, commonly to express AND/OR routing. Use only when the connected relationships have the same type and the model defines the junction semantics.

Do not infer causality, data transfer, timing, or responsibility from visual proximity. The reference cards do not provide the full permitted source/target matrix; flag endpoint legality as uncertain when it cannot be established from the available specification.
