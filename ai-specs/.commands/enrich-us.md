Por favor, analiza y corrige el ticket de Github: $ARGUMENTS.

Sigue estos pasos:

1. Utiliza el MCP de GitHub para obtener los detalles del ticket, ya sea mediante el ID/número del mismo o usando palabras clave que hagan referencia a él o indiquen su estado (por ejemplo, "el que está en curso").
2. Actúa como un experto en el producto con conocimientos técnicos.
3. Comprende el problema descrito en el ticket.
4. Determina si la Historia de Usuario está detallada exhaustivamente conforme a las mejores prácticas del producto: debe incluir una descripción completa de la funcionalidad, una lista detallada de los campos que se actualizarán, la estructura y las URL de los endpoints necesarios, los archivos que se modificarán según la arquitectura y las mejores prácticas, los pasos requeridos para considerar la tarea completada, las instrucciones para actualizar la documentación pertinente o crear pruebas unitarias, y los requisitos no funcionales relacionados con seguridad, rendimiento, etc.
5. Si a la historia de usuario le faltan los detalles técnicos y específicos necesarios para que el desarrollador pueda completarla con total autonomía, redacta una versión mejorada que sea más clara, específica y concisa, alineada con las mejores prácticas del producto descritas en el paso 4. Utiliza el contexto técnico que encontrarás en @documentation. Presenta el resultado en formato Markdown.
6. Actualiza el ticket en Github añadiendo el nuevo contenido después del original y marcando cada sección con las etiquetas h2 [original] y [enhanced]. Aplica un formato adecuado para garantizar la legibilidad y claridad visual, utilizando los elementos de texto apropiados (listas, fragmentos de código, etc.).
7. Si el estado del ticket era "To refine" (Para refinar), mueve la tarea a la columna "Pending refinement validation" (Pendiente de validación de refinamiento).