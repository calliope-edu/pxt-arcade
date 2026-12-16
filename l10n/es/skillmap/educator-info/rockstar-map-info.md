# ¡Sobre el laberinto de la estrella del rock de los 80!

**Una página para docentes y familias**

El mapa de habilidades **¡Laberinto de la estrella del rock de los 80!** pone en práctica conceptos básicos de juegos con bloques de código sencillos de MakeCode Arcade.

En estas actividades cortas, el alumnado coloca un sprite de estrella del rock en un laberinto entre bastidores, donde tiene que recoger instrumentos después de un concierto y esquivar a los fans. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

La propuesta está diseñada para alumnado de entre 11 y 14 años e incluye un total de 3 tutoriales (unos 22 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| Atrapado entre bastidores | 7 | Introducción | Movimiento, creación |
| Recoge tu equipo | 8 | Laberinto | Eventos, puntuación |
| ¡Esquiva a los fans! | 7 | Laberinto | Eventos, puntuación, temporizador |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código escrito antes. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el laberinto de la estrella del rock de los 80, el alumnado habrá tenido sus primeras experiencias con la informática y con elementos de diseño de juegos en MakeCode Arcade.

En concreto, trabaja los siguientes temas:

- Eventos
- Movimiento
- Colisiones
- Puntuación
- Temporizador

### Proyectos

A lo largo de estos proyectos, el alumnado construye paso a paso un juego en el que la estrella del rock se mueve por la zona de bastidores, gana puntos al recoger instrumentos y pierde puntos cuando se encuentra con un fan entusiasmado.

```package
pxt-tilemaps=github:microsoft/pxt-tilemaps/
```

#### 1. Atrapado entre bastidores
| Actividad | Atrapado entre bastidores (7 min) |
|---|---|
| ![Vista previa de Atrapado entre bastidores](/static/skillmap/rockstar/rockstar1.gif) | Crea una estrella del rock entre bastidores después del concierto y no la pierdas de vista mientras se mueve por el escenario. |
| Bloques usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[let miSprite: Sprite=null; controller.moveSprite(miSprite)]``<br/>``[tiles.placeOnRandomTile()]``<br/>``[let miSprite: Sprite=null; scene.cameraFollowSprite(miSprite)]`` |
| Solución de ejemplo | [Proyecto Atrapado entre bastidores](https://makecode.com/_FM1DbPhEia87) |

#### 2. Recoge tu equipo
| Actividad | Recoge tu equipo (8 min) |
|---|---|
| ![Vista previa de Recoge tu equipo](/static/skillmap/rockstar/rockstar2.gif) | Haz que tu estrella del rock gane puntos al recoger instrumentos y ponle un final al juego. |
| Bloques usados | ``[scene.onOverlapTile()]``<br/>``[tiles.setTileAt(location, assets.tile`transparency16`)]``<br/>``[info.changeScoreBy(1)]``<br/>``[game.gameOver(true)]`` |
| Solución de ejemplo | [Proyecto Recoge tu equipo](https://makecode.com/_aE3eYm23wad3) |

#### 3. ¡Esquiva a los fans!
| Actividad | ¡Esquiva a los fans! (7 min) |
|---|---|
| ![Vista previa de ¡Esquiva a los fans!](/static/skillmap/rockstar/rockstar3.gif) | Añade fans demasiado entusiastas que se llevan puntos como recuerdo si la estrella del rock no consigue esquivarlos. |
| Bloques usados | ``[scene.onOverlapTile()]``<br/>``[tiles.setTileAt(location, assets.tile`transparency16`)]``<br/>``[info.changeScoreBy(-1)]``<br/>``[info.startCountdown(0)]`` |
| Solución de ejemplo | [Proyecto ¡Esquiva a los fans!](https://makecode.com/_dW115JWAR2d0) |