# Sobre "Tres en raya de gemas"

**Una página para docentes y familias**

El mapa de habilidades **Tres en raya de gemas** introduce conceptos intermedios de diseño de juegos y de informática mediante la creación de un clásico juego de puzles de tipo "match-3".

En estas actividades, el alumnado crea con MakeCode Arcade un juego de puzles en el que intercambia teselas para formar filas de 3 o más símbolos iguales. Este mapa de habilidades está pensado para estudiantes que ya conocen un poco MakeCode y quieren explorar conceptos más avanzados como funciones, arrays y bucles anidados.

La propuesta está diseñada para alumnado de entre 11 y 14 años e incluye un total de 3 tutoriales (unos 45–60 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización y una insignia.

|                 | Minutos* | Conceptos clave |
| --------------- | -------- | ------------ |
| **Unidad 1** | **45-60** |  |
| Tres en raya de gemas – Parte 1 | 15 | Sprites, mapas de teselas, arrays, funciones |
| Tres en raya de gemas – Parte 2 | 20 | Movimiento, bucles anidados, funciones, condicionales |
| Tres en raya de gemas – Parte 3 | 15 | Variables, posiciones de teselas, lógica del juego |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código ya escrito. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar **Tres en raya de gemas**, el alumnado habrá conocido varios conceptos avanzados de juegos arcade con MakeCode Arcade.

En concreto, trabaja los siguientes temas:

#### Conceptos de informática

- **Funciones**: crear y llamar a bloques de código reutilizables
- **Arrays**: guardar colecciones de datos (símbolos de gemas) y acceder a ellas
- **Bucles anidados**: usar bucles dentro de bucles para recorrer varios conjuntos de datos
- **Variables booleanas**: seguir estados de verdadero/falso para la lógica del juego
- **Condicionales**: tomar decisiones según el estado del juego
- **Eventos**: responder a las entradas del usuario (pulsaciones de botones)
- **Variables**: guardar y cambiar datos (posiciones de teselas, imágenes para intercambiar)

#### Conceptos de diseño de juegos

- **Mapas de teselas**: usar tableros de juego basados en cuadrículas
- **Sprites**: crear objetos visibles del juego (cursor)
- **Movimiento**: movimiento por cuadrícula con posicionamiento exacto al píxel
- **Reconocimiento de patrones**: detectar coincidencias en filas y columnas
- **Puntaje**: seguir y mostrar los puntos de quien juega
- **Criterios para ganar o perder**: terminar el juego según cómo juegue cada persona
- **Efectos de sonido**: añadir respuesta sonora a las coincidencias
- **Efectos visuales**: usar efectos de partículas para celebrar las coincidencias

### Tutoriales

El alumnado construye su juego de puzles paso a paso trabajando los 3 tutoriales del mapa de habilidades. Empieza con un tablero sencillo y un cursor, añade la lógica para detectar coincidencias y, por último, programa el intercambio de teselas que da vida al juego.

#### Parte 1

| Actividad | Tres en raya de gemas – Parte 1 (15 min) |
|---|---|
| ![Vista previa de la parte 1](/static/skillmap/3-in-a-row/3-in-a-row1.png) | Preparar el tablero con un mapa de teselas, crear un sprite de cursor, crear un array con símbolos de gemas y escribir una función que rellene las teselas vacías con gemas aleatorias. |
| Bloques usados | ``[scene.setBackgroundColor(13)]``<br/>``[let cursor = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[cursor.setPosition(80, 56)]``<br/>``[tiles.setCurrentTilemap(tilemap`level1`)]``<br/>``[let symbols = [assets.tile`Gem1`, assets.tile`Gem2`]]``<br/>``[function fillEmptyTiles () {}]``<br/>``[for (let emptyTile of tiles.getTilesByType(assets.tile`transparency16`)) {}]``<br/>``[tiles.setTileAt(emptyTile, symbols._pickRandom())]``<br/>``[info.setScore(0)]`` |
| Solución de ejemplo | [Proyecto Tres en raya de gemas – Parte 1](https://makecode.com/_fhYPxPb9j7K9) |

#### Parte 2

| Actividad | Tres en raya de gemas – Parte 2 (20 min) |
|---|---|
| ![Vista previa de la parte 2](/static/skillmap/3-in-a-row/3-in-a-row2.png) | Añadir el movimiento del cursor con los botones de flecha, crear con la extensión "Tile Scanner" una función que busque y elimine filas de tres, y añadir efectos de sonido y respuesta visual. |
| Bloques usados | ``[controller.up.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[cursor.y += -16]``<br/>``[function clearMatches () {}]``<br/>``[let cleared = false]``<br/>``[for (let gem of symbols) {}]``<br/>``[for (let location of tileScanner.scanForLines()) {}]``<br/>``[tileScanner.setTileAtLocations(location, assets.tile`transparency16`)]``<br/>``[cursor.startEffect(effects.confetti, 500)]``<br/>``[music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)]``<br/>``[info.changeScoreBy(1)]``<br/>``[if (!(cleared)) { game.gameOver(false) }]`` |
| Solución de ejemplo | [Proyecto Tres en raya de gemas – Parte 2](https://makecode.com/_9ocWr34CCciR) |

#### Parte 3

| Actividad | Tres en raya de gemas – Parte 3 (15 min) |
|---|---|
| ![Vista previa de la parte 3](/static/skillmap/3-in-a-row/3-in-a-row3.png) | Crear con el botón A la lógica para intercambiar teselas, obtener posiciones de teselas, guardar e intercambiar imágenes de teselas y llamar a la función de búsqueda de coincidencias después de cada intercambio. |
| Bloques usados | ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[locationRight = cursor.tilemapLocation()]``<br/>``[locationLeft = locationRight.getNeighboringLocation(CollisionDirection.Left)]``<br/>``[swapImage = tiles.tileImageAtLocation(locationRight)]``<br/>``[tiles.setTileAt(locationRight, tiles.tileImageAtLocation(locationLeft))]``<br/>``[tiles.setTileAt(locationLeft, swapImage)]``<br/>``[clearMatches()]`` |
| Solución de ejemplo | [Proyecto Tres en raya de gemas – Parte 3](https://makecode.com/_AreWAHeJFUxt) |

### Ideas para ampliar el juego

Cuando el alumnado haya terminado el último tutorial, puede hacer clic en **"Guardar en mis proyectos"** en la página del mapa de habilidades. Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunas ampliaciones que pueden probar:

- **Añadir un temporizador**: crear más presión con una cuenta regresiva
- **Añadir música de fondo**: hacer el juego más envolvente con música ambiental
- **Crear gemas especiales de potenciador**: añadir gemas con puntos extra o habilidades especiales
- **Programar reacciones en cadena**: si las nuevas teselas forman coincidencias, provocar más eliminaciones
- **Añadir intercambio vertical**: crear una forma de girar el cursor para intercambiar en vertical
- **Añadir animaciones**: animar las gemas al aparecer o desaparecer
- **Permitir varios intercambios fallidos**: dar a quien juega una barra de vidas que baje con los malos intercambios
- **Diseñar nuevos gráficos de gemas**: sustituir las gemas predeterminadas por diseños propios

### ¿Y ahora qué?

Al terminar "Tres en raya de gemas", el alumnado puede seguir su viaje con MakeCode Arcade con estas actividades:

* [Salto en la jungla](https://arcade.makecode.com/--skillmap#docs:/skillmap/jungle) – Crear un juego de plataformas con saltos y obstáculos
* [Explorador espacial](https://arcade.makecode.com/--skillmap#docs:/skillmap/space) – Construir un juego de aventuras en el espacio
* [Carrera de monster trucks](https://arcade.makecode.com/--skillmap#docs:/skillmap/racer) – Diseñar un juego de carreras con monster trucks

```package
tileScanner=github:riknoll/arcade-tile-scanner
```
