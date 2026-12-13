# Catálogo de relaciones ArchiMate 3.1

Este resumen sigue las categorías de las fichas de referencia del proyecto. Usa la relación más específica respaldada por la evidencia; este documento no contiene la matriz completa de compatibilidad entre extremos.

## Relaciones estructurales

- **Composition**: relación fuerte entre un todo y sus partes; la parte pertenece al elemento compuesto.
- **Aggregation**: agrupación entre un todo y sus partes, donde la parte puede existir independientemente del todo.
- **Assignment**: vincula un elemento de estructura activa con el comportamiento que realiza, o un rol con un actor.
- **Realization**: indica que un elemento más concreto implementa o realiza uno más abstracto.

## Relaciones de dependencia

- **Serving**: un elemento de origen proporciona funcionalidad a otro; conserva la dirección indicada por la notación.
- **Access**: un comportamiento lee, escribe o utiliza de otro modo un elemento de estructura pasiva.
- **Influence**: un elemento motivacional afecta a otro; etiqueta el efecto cuando se conozca.
- **Association**: relación genérica cuando no hay evidencia que respalde otra más específica.

## Relaciones dinámicas

- **Triggering**: orden temporal o causal entre elementos de comportamiento o eventos.
- **Flow**: transferencia de información, valor u otro elemento especificado entre comportamientos.

## Otras relaciones

- **Specialization**: un elemento es un tipo más específico de otro.

## Conector de relaciones

- **Junction**: conecta rutas de relaciones, normalmente para expresar una ramificación AND/OR. Úsala solo si las relaciones conectadas son del mismo tipo y el modelo define la semántica de la unión.

No infieras causalidad, transferencia de datos, temporalidad ni responsabilidad por proximidad visual. Las fichas de referencia no incluyen la matriz completa de orígenes y destinos permitidos; señala como incierta la validez de los extremos cuando no pueda determinarse a partir de la especificación disponible.
