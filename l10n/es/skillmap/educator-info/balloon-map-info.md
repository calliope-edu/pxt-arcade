# Globos que explotan

**Una página para docentes y familias**

El mapa de habilidades **Globos que explotan** introduce conceptos sencillos de diseño de juegos y de informática mediante la creación de un juego de competición en el que se hacen explotar globos.

En esta serie de actividades, el alumnado crea un sencillo juego de clics con MakeCode Arcade. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca experiencia programando.

Diseñada para alumnado de entre 10 y 15 años, esta propuesta incluye un total de 3 tutoriales principales (unos 50 minutos de clase) y un tutorial opcional (unos 30 minutos de clase). Al final del nivel 3, el alumnado recibe un certificado de finalización y una insignia.

|                 | Minutos* |  Conceptos clave |
| --------------- | -------- |  ------------ |
| Crea un juego de clics    |15  |  Eventos, puntos, temporizador |
| Haz explotar el globo   |15 |  Sprites, escalado, eventos |
| Ínflalo   |20  |  Animación, eventos |
| Fiesta para dos   |30  |  Repetición |


\* Los minutos son orientativos y se refieren al tiempo necesario para seguir las instrucciones. Recomendamos reservar tiempo adicional para la creatividad y la depuración. Es probable que el alumnado más avanzado o de más edad avance casi el doble de rápido.

### Objetivos de aprendizaje

Al terminar **Globos que explotan**, el alumnado habrá conocido todos los elementos que necesita para crear su propio juego de clics con MakeCode Arcade.

En concreto, conocerá los siguientes temas:

#### Conceptos de informática

- Eventos y flujo del programa
- Entradas del usuario
- Variables


#### Conceptos de diseño de juegos

- Sprites
- Escalado
- Puntuación del juego
- Condiciones para ganar o perder
- Animación




#### 1. Crea un juego de clics

| Actividad | Crea un juego de clics (15 min) |
|---|---|
| ![Vista previa de Crea un juego de clics](/static/skillmap/balloon/balloon1.gif) | Conoce MakeCode Arcade y crea un sencillo juego de clics. |
| Bloques usados | ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]`` <br/> ``[info.startCountdown(10)]``<br/>``[info.player1.changeScoreBy(1)]``|
| Solución propuesta | [Proyecto Crea un juego de clics](https://makecode.com/_M3JP02fdg2tT) |

#### 2. Haz explotar el globo

| Actividad | Haz explotar el globo (15 min) |
|---|---|
| ![Vista previa de Haz explotar el globo](/static/skillmap/balloon/balloon2.gif) | ¡Añade un globo que se infla con cada clic! Te sorprenderá lo grande que se pone antes de que se acabe el tiempo. |
| Bloques usados | ``[scene.setBackgroundColor(1)]`` <br/> ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]`` <br/> `` [let myMouse: Sprite = null; myMouse.setPosition(50, 93)]`` <br/> ``[scaling.scaleByPixels(miSprite, 1, ScaleDirection.Uniformly, ScaleAnchor.Bottom)]`` <br/> ``[sprites.onOverlap(SpriteKind.Player, SpriteKind.Player, function (sprite, otroSprite) {})]`` <br/> ``[game.gameOver(true)]`` |
| Solución propuesta | [Proyecto Haz explotar el globo](https://makecode.com/_LTehszFPdDsm) |

#### 3. Ínflalo

| Actividad | Ínflalo (20 min) |
|---|---|
| ![Vista previa de Ínflalo](/static/skillmap/balloon/balloon3.gif) | ¡Añade un personaje de feria que infla tu globo! ¿Lo conseguirás antes de que se acabe el tiempo? |
| Bloques usados | ``[controller.A.onEvent(ControllerButtonEvent.Released, function () {})]`` <br/>  `` [let myMouse: Sprite = null; myMouse.setImage(img`.`)]`` |
| Solución propuesta | [Proyecto Ínflalo](https://makecode.com/_KipDKK94Faog) |


#### 4. Fiesta para dos

| Actividad | Fiesta para dos (30 min) |
|---|---|
| ![Vista previa de Fiesta para dos](/static/skillmap/balloon/balloon4.gif) | ¡Quita el temporizador y añade un segundo jugador para una competición de verdad! |
| Bloques usados | ``[controller.B.onEvent(ControllerButtonEvent.Pressed, function () {})]`` <br/> ``[controller.B.onEvent(ControllerButtonEvent.Released, function () {})]`` <br/>``[info.player2.changeScoreBy(1)]`` |
| Solución propuesta | [Proyecto Fiesta para dos](https://arcade.makecode.com/S70036-65158-11283-34659) |


##### Ideas para seguir desarrollando

Al terminar **Globos que explotan**, el alumnado puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Pueden probar estos cambios:

- Sustituir los animales que inflan los globos por algo nuevo.
- Hacer que los globos crezcan aún más rápido para que el juego sea más corto.
- Reproducir un efecto de sonido cada vez que el globo se haga más grande.


### ¿Y ahora qué?

Al terminar Globos que explotan, el alumnado puede continuar con estas actividades:

* [Crea un explorador espacial](https://arcade.calliope.cc/skillmap#docs:/skillmap/space)
* [Carrera de monster trucks](https://arcade.calliope.cc/skillmap#docs:/skillmap/racer)


```package
simple-blocks=github:microsoft/arcade-tutorial-extensions/simple-blocks/
arcade-text=github:microsoft/arcade-text/
pxt-sprite-scaling=github:microsoft/pxt-common-packages/libs/sprite-scaling
```
