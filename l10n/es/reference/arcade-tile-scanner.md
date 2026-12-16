# arcade-tile-scanner

Esta extensión busca automáticamente teselas en un mapa de teselas que cumplan ciertas reglas que puedes definir tú. Por ejemplo, podrías usarla para encontrar todas las teselas de hierba que están junto a una tesela de pared, o para averiguar a cuántas teselas está una posición de la pared más cercana, o

Todos los bloques de esta extensión tienen páginas de ayuda que puedes leer en el editor de MakeCode. ¡Solo tienes que hacer clic con el botón derecho en el bloque y elegir "Ayuda" para encontrar la documentación de referencia!

## Métodos de búsqueda

Esta extensión admite distintos métodos de búsqueda.

### Buscar desde una posición en una dirección

Este bloque empieza en la posición indicada y avanza tesela a tesela en la dirección indicada hasta que llega al borde del mapa o la regla deja de cumplirse.

Es superpráctico para trampas que se activan con el movimiento y que deben dispararse cuando el personaje pasa por delante.

Por ejemplo, este proyecto usa el bloque para estalactitas que caen cuando el personaje pasa por debajo:

https://makecode.com/_YqjAyPLpH2LW

Este proyecto usa el bloque para trampas de flechas que se activan con el movimiento:

https://makecode.com/_39XKoUaFxDWu

### Búsqueda en anchura desde una posición

Este bloque hace una [búsqueda en anchura](https://en.wikipedia.org/wiki/Breadth-first_search) desde la posición indicada y encuentra todas las teselas que tienen la misma imagen que la tesela inicial o que cumplen una regla. Dicho de otra forma: selecciona todas las teselas de una zona conectada que cumplen la regla.

Esto es útil para seleccionar zonas de tu mapa de teselas. Por ejemplo, en este proyecto se usa la búsqueda en anchura para seleccionar todas las teselas de un lago de lava, para que se puedan enfriar con un disparo de hielo:

https://makecode.com/_fMdXmoiHbbMA

### Encontrar todas las posiciones que cumplen una regla

Este bloque devuelve todas las posiciones de un mapa de teselas que cumplen la regla indicada.

En este proyecto lo usamos para encontrar todas las teselas de agua que tocan una tesela de hielo, y así hacemos que el hielo crezca de tesela en tesela:

https://makecode.com/_LVhHi9Uzf0hw

### Buscar líneas que cumplen una regla

Este bloque busca líneas horizontales o verticales que cumplen la regla. A diferencia de los métodos de búsqueda anteriores, este bloque devuelve un arreglo bidimensional de posiciones en lugar de un arreglo simple. Cada arreglo interior representa una línea encontrada, y las líneas están ordenadas de la más larga a la más corta.

¡Este bloque es especialmente bueno para juegos de puzles con bloques que caen! Encontrarás un ejemplo de uso en la función clear matches de este proyecto:

https://makecode.com/_eYgUxDd5bgpk

### Buscar grupos que cumplen una regla

Este bloque encuentra todos los grupos conectados de posiciones que cumplen la regla. Imagina que se hace una búsqueda en anchura (BFS) por separado para cada tesela del mapa de teselas y se devuelven todos los grupos encontrados a la vez. Igual que el bloque "scan for lines", este bloque devuelve un arreglo bidimensional, ordenado del grupo más grande al más pequeño.

¡Este bloque también es útil para juegos de puzles con bloques que caen! Úsalo para quitar todas las coincidencias con un número determinado de teselas:

https://makecode.com/_hF66Yz365b4m

Fuente: [riknoll/arcade-tile-scanner](https://github.com/riknoll/arcade-tile-scanner/tree/v0.0.1) (v0.0.1)

```package
arcade-tile-scanner
```
