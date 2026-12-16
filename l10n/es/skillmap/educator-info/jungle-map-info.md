# Sobre Salto en la jungla

**Una página para docentes y familias**

**Salto en la jungla** introduce una serie de elementos de diseño de juegos en MakeCode Arcade.

En estas actividades, el alumnado crea con MakeCode Arcade su propio juego de plataformas. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando. Con ayuda de instrucciones paso a paso, dan vida a un mono en un mundo lleno de obstáculos peligrosos y joyas para recoger.

La propuesta está diseñada para alumnado de entre 11 y 15 años e incluye un total de 8 tutoriales (unos 68+ minutos de clase), repartidos en 2 unidades. Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| **Unidad 1** | **38** |  |  |
| Mono en movimiento | 10 | Introducción | Movimiento, aceleración, entradas del usuario, gravedad |
| Fin del juego | 8 | Plataformas | Eventos, puntuación |
| Grandes saltos | 10 | Plataformas | Entradas del usuario, creación |
| ¡Por los aires! | 10 | Plataformas | Entradas del usuario, proyectiles, animación, eventos, destrucción |
| **Unidad 2** | **30+** |  |  |
| ¡Cuidado! | 10 | Plataformas | Eventos, destrucción, indicador de vidas |
| Animaciones | 12 | Plataformas | Eventos, animación |
| Nivel extra | 8 | Plataformas | Eventos, animación |
| Hazlo tuyo | N/D | Plataformas | Diseño gráfico, personalización del juego, diseño de niveles |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código escrito antes. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar Salto en la jungla, el alumnado habrá conocido muchos conceptos de los juegos de plataformas en MakeCode Arcade.

En concreto, trabaja los siguientes temas:

#### Conceptos de informática

- Eventos
- Entradas del usuario

#### Conceptos de diseño de juegos

- Movimiento
- Aceleración
- Gravedad
- Creación
- Proyectiles
- Animación
- Destrucción
- Indicador de vidas
- Niveles
- Mostrar texto
- Diseño gráfico
- Personalización del juego
- Diseño de niveles

### Proyectos

A lo largo de estos proyectos, el alumnado construye su juego paso a paso. Verá cómo el mono pasa de ser un ser sencillo que solo puede moverse a convertirse en un _maestro_ animado de la carrera y el salto, que crea sus propias plataformas, hace volar obstáculos y recoge joyas en varios mundos.

#### 1. Mono en movimiento

| Actividad | Mono en movimiento (10 min) |
|---|---|
| ![Vista previa de Mono en movimiento](/static/skillmap/jungle/jungle1.gif) | Configura los movimientos laterales y de salto de tu mono. |
| Bloques usados | ``[miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.moveSprite(miSprite, 0, 0)]``<br/>``[let miSprite: Sprite=null; miSprite.ay = 0]``<br/>``[scene.cameraFollowSprite(miSprite)]``<br/>``[controller.up.onEvent()]``<br/>``[let miSprite: Sprite=null; sprites.gravity_jump(miSprite)]`` |
| Solución de ejemplo | [Proyecto Mono en movimiento](https://makecode.com/_2cdMJY6x5F1U) |

#### 2. Fin del juego

| Actividad | Fin del juego (8 min) |
|---|---|
| ![Vista previa de Fin del juego](/static/skillmap/jungle/jungle2.gif) | Añade a tu juego las opciones de ganar, perder y conseguir puntos. |
| Bloques usados | ``[scene.onOverlapTile()]``<br/>``[game.gameOver(true)]``<br/>``[info.changeScoreBy()]`` |
| Solución de ejemplo | [Proyecto Fin del juego](https://makecode.com/_TPD1cCdtVD6i) |

#### 3. Grandes saltos

| Actividad | Grandes saltos (10 min) |
|---|---|
| ![Vista previa de Grandes saltos](/static/skillmap/jungle/jungle3.gif) | Haz que los obstáculos sean más fáciles haciendo aparecer plataformas debajo de tu mono. |
| Bloques usados | ``[controller.A.onEvent()]``<br/>``[tiles.setWallAt(tiles.locationInDirection(tiles.locationOfSprite(miSprite), CollisionDirection.Bottom), true)]``<br/>``[tiles.setTileAt(tiles.locationInDirection(tiles.locationOfSprite(miSprite), CollisionDirection.Bottom), assets.tile`bounce`)]`` |
| Solución de ejemplo | [Proyecto Grandes saltos](https://makecode.com/_V5VcYsFw62h0) |

#### 4. ¡Por los aires!

| Actividad | ¡Por los aires! (10 min) |
|---|---|
| ![Vista previa de ¡Por los aires!](/static/skillmap/jungle/jungle4.gif) | Quita plataformas de en medio con dinamita. |
| Bloques usados | ``[controller.B.onEvent()]``<br/>``[let miSprite: Sprite=null; proyectil = sprites.createProjectileFromSprite(img`.`, miSprite, 0, 0)]``<br/>``[let proyectil: Sprite=null; proyectil.setFlag(SpriteFlag.GhostThroughWalls, true)]``<br/>``[animation.runImageAnimation()]``<br/>``[scene.onOverlapTile()]``<br/>``[let tiles: Sprite=null; tiles.setWallAt(location, false)]``<br/>``[let tiles: Sprite=null; tiles.setTileAt(location, assets.tile`transparency16`)]`` |
| Solución de ejemplo | [Proyecto ¡Por los aires!](https://makecode.com/_dRsUjvEJj8K7) |

#### 5. ¡Cuidado!

| Actividad | ¡Cuidado! (10 min) |
|---|---|
| ![Vista previa de ¡Cuidado!](/static/skillmap/jungle/jungle5.gif) | Haz que tu dinamita sea más peligrosa y destructiva. |
| Bloques usados | ``[sprites.onOverlap()]``<br/>``[let otroSprite: Sprite=null; otroSprite.destroy()]``<br/>``[info.changeLifeBy(-1)]``<br/>``[scene.onOverlapTile()]`` |
| Solución de ejemplo | [Proyecto ¡Cuidado!](https://makecode.com/_C4XbyuU4tV3y) |

#### 6. Animaciones

| Actividad | Animaciones (12 min) |
|---|---|
| ![Vista previa de Animaciones](/static/skillmap/jungle/jungle6.gif) | ¡Anima a tu mono! |
| Bloques usados | ``[controller.left.onEvent()]``<br/>``[animation.runImageAnimation()]`` |
| Solución de ejemplo | [Proyecto Animaciones](https://makecode.com/_hU3ULXVvq02F) |

#### 7. Nivel extra

| Actividad | Nivel extra (8 min) |
|---|---|
| ![Vista previa de Nivel extra](/static/skillmap/jungle/jungle7.gif) | Añade otro nivel a tu juego. |
| Bloques usados | ``[scene.onOverlapTile()]``<br/>``[scene.setBackgroundImage(img`.`)]``<br/>``[tiles.setTilemap()]``<br/>``[animation.runMovementAnimation()]``<br/>``[let miSprite: Sprite=null; miSprite.say("Level 2!", 500)]`` |
| Solución de ejemplo | [Proyecto Nivel extra](https://makecode.com/_2oiXEVKaK29s) |

#### 8. Hazlo tuyo

| Actividad | Hazlo tuyo |
|---|---|
| ![Vista previa de Hazlo tuyo](/static/skillmap/jungle/jungle8.gif) | ¡Cambia tus imágenes y mapas de teselas para crear un juego totalmente tuyo! |
| Bloques usados | _Ninguno_ |
| Solución de ejemplo | N/D |

##### Ideas para personalizar el juego

Mientras el alumnado trabaja en «Hazlo tuyo», le animamos a planificar cómo quiere adaptar este juego a sus propios intereses. Estas preguntas pueden ayudar:

- ¿Qué tipo de mundo me gustaría explorar? ¡Rediseña la escena con el entorno que elijas!
- ¿Qué animal o ser encajaría en ese mundo? ¡Sustituye el mono por el ser que elijas!
- ¿Qué obstáculos supondrían un reto para mi personaje? ¿Cómo puedo incluirlos de forma creativa?
- ¿Qué provisiones necesito para explorar ese mundo? ¡Sustituye las joyas por esas provisiones!
