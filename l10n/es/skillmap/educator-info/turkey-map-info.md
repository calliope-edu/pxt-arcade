# Sobre el Día del pavo

**Una página para docentes y familias**

**Día del pavo** introduce elementos de diseño de juegos con MakeCode Arcade.

En esta serie de actividades, el alumnado crea su propio juego de plataformas con
MakeCode Arcade. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.
Con instrucciones paso a paso construyen
un juego en el que guían a su pavo hacia la libertad y rescatan a sus amigos por el camino.

Esta propuesta está diseñada para alumnado de entre 10 y 16 años e incluye un total de 3 tutoriales (unos 25 minutos de clase).
Al final de este itinerario de aprendizaje, el alumnado recibe un certificado de participación.

|                 | Minutos* | Conceptos clave |
| --------------- | -------- | ------------ |
| Mueve el pavo | 10 | Movimiento, aceleración, eventos, gravedad |
| Reúne una bandada | 10 | Superposición, puntuación |
| Ganar o perder | 5 | Temporizador, condiciones de victoria |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones tal y como se describen. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código escrito antes. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el Día del pavo, el alumnado habrá conocido varios conceptos de los juegos de plataformas con MakeCode Arcade.

En concreto, trabaja los siguientes temas:

#### Conceptos de informática

- Eventos
- Entradas del usuario

#### Conceptos de diseño de juegos

- Movimiento
- Aceleración
- Gravedad
- Creación de recursos
- Proyectiles

### Proyectos

A lo largo de estos proyectos, el alumnado amplía su juego paso a paso. Verá cómo el pavo pasa de ser un ser sencillo que solo puede moverse
a convertirse en un _maestro_ del salto que rescata a otras aves y gana puntos por ello.

#### 1. Mueve el pavo

| Actividad | Mueve el pavo (10 min) |
|---|---|
| ![Vista previa de Mueve el pavo](/static/skillmap/turkey/turkey1.gif) | Configura los movimientos laterales y de salto de tu pavo. |
| Bloques usados | ``[miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.moveSprite(miSprite, 0, 0)]``<br/>``[let miSprite: Sprite=null; miSprite.ay = 0]``<br/>``[scene.cameraFollowSprite(miSprite)]``<br/>``[controller.A.onEvent()]`` |
| Solución propuesta | [Proyecto Mueve el pavo](https://makecode.com/_awyEh4E58XEK) |

#### 2. Reúne una bandada

| Actividad | Reúne una bandada (10 min) |
|---|---|
| ![Vista previa de Reúne una bandada](/static/skillmap/turkey/turkey2.gif) | Gana puntos y libera a los pavos de sus jaulas. |
| Bloques usados | ``[scene.onOverlapTile()]``<br/>``[info.changeScoreBy()]`` <br/>``[tiles.setTileAt(location, assets.tile`transparency16`)]`` <br/>``[let turkey: Sprite=null;tiles.placeOnTile(turkey, location)]``  <br/>``[let turkey: Sprite=null;turkey.follow(miSprite)]``|
| Solución propuesta | [Reúne una bandada](https://makecode.com/_eH5FKDRqV9Dd) |

#### 3. Ganar o perder

| Actividad | Ganar o perder (5 min) |
|---|---|
| ![Vista previa de Ganar o perder](/static/skillmap/turkey/turkey3.gif) | Añade condiciones de victoria y derrota. |
| Bloques usados | ``[scene.onOverlapTile()]``<br/>``[game.gameOver(true)]``<br/>``[info.onCountdownEnd()]`` <br/>``[info.startCountdown(120)]`` |
| Solución propuesta | [Proyecto Ganar o perder](https://makecode.com/_3a81pJ6t1dHX) |



##### Ideas para seguir desarrollando

Cuando el alumnado haya terminado el mapa de habilidades, le animamos a planificar cómo quiere cambiar
este juego según sus propios intereses. Estas preguntas pueden ayudar:

- ¿Qué tipo de mundo me gustaría explorar? ¡Rediseña la escena en el entorno que elijas!
- ¿Qué animal o ser encajaría en ese mundo? ¡Sustituye el pavo por el ser que elijas!
- ¿Qué objetos podría recoger mi personaje? ¿Cómo puedo incluirlos de forma creativa?
