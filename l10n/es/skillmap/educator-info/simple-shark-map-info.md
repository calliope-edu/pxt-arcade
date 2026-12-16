# Sobre el mapa de habilidades «Aventura del tiburón»

**Una página para docentes y familias**

**Aventura del tiburón** introduce una serie de elementos de diseño de juegos de MakeCode Arcade.

En estas actividades, el alumnado crea un juego de MakeCode Arcade en el que protege a su tiburón de los submarinos mientras busca comida. Esta actividad está pensada para estudiantes que son nuevos en MakeCode y tienen una experiencia programando entre escasa y media. Con ayuda de instrucciones paso a paso, se centran en 3 temas principales al desarrollar el juego: destruir enemigos, recoger comida y hacer sus propias personalizaciones.

La propuesta está diseñada para alumnado de entre 10 y 16 años e incluye un total de 5 tutoriales (unos 32 minutos de clase como mínimo). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| **Día 1**           |          |           |              |
| Nadar con tiburones | 7 | Introducción | Movimiento, eventos, proyectiles |
| Comida, no amigos | 7 | Juego de recolección | Eventos, posicionamiento, números aleatorios, movimiento |
| ¡Que aproveche! | 8 | Juego de recolección | Eventos, destrucción, puntuación |
| Bajo el mar | 8 | Juego de recolección | Bucles, diseño, posicionamiento, números aleatorios |
| Anima tu juego | 10+ | Diseño | Diseño gráfico, efectos |


\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código ya escrito. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el mapa de habilidades **Aventura del tiburón**, el alumnado habrá conocido varios conceptos clásicos de los juegos arcade con MakeCode Arcade.

En concreto, trabaja los siguientes temas:

#### Conceptos de informática

- Eventos
- Bucles
- Variables

#### Conceptos de diseño de juegos

- Movimiento
- Posicionamiento
- Azar
- Efectos
- Puntuación
- Velocidad
- Diseño gráfico



#### 1. Nadar con tiburones

| Actividad | Nadar con tiburones (7 min) |
|---|---|
| ![Vista previa de Nadar con tiburones](/static/skillmap/shark/shark1.gif) | Prepara tu tiburón marino que dispara láseres. |
| Bloques usados | ``[scene.setBackgroundColor(0)]``<br/>``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.moveSprite(miSprite)]``<br/>``[let miSprite: Sprite = null; miSprite.setStayInScreen(true)]``<br>``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[proyectil = sprites.createProjectileFromSprite(img`.`, miSprite)]``|
| Solución de ejemplo | [Proyecto Nadar con tiburones](https://makecode.com/_ghyiPCDsJLAC) |




#### 2. Comida, no amigos

| Actividad | Comida, no amigos (7 min) |
|---|---|
| ![Vista previa de Comida, no amigos](/static/skillmap/shark/shark2.gif) | De vuelta en un océano sin enemigos: en este tutorial haces aparecer comida para tu tiburón. |
| Bloques usados | ``[game.onUpdateInterval()]``<br/>``[myFood = sprites.create(img`.`, SpriteKind.Food)]``<br/>``[let myFood: Sprite = null; let miSprite: Sprite = null; myFood.setPosition(0 + miSprite.x, randint())]``<br/>``[let myFood: Sprite = null; myFood.vx = 0]``|
| Solución de ejemplo | [Proyecto Comida, no amigos](https://makecode.com/_dLJHiifhR2ev) |

#### 3. ¡Que aproveche!

| Actividad | ¡Que aproveche! (8 min) |
|---|---|
| ![Vista previa de ¡Que aproveche!](/static/skillmap/shark/shark3.gif) | Este juego amplía el último nivel. Anima cómo se comen los peces y conviértelo en un juego. |
| Bloques usados | ``[sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {})]``<br/>``[let otroSprite: Sprite = null; otroSprite.destroy(effects.disintegrate,)]``<br/>``[info.changeScoreBy()]``<br/>``[info.startCountdown()]``<br/>``[info.onCountdownEnd(function () {})]``<br/>``[game.gameOver(true)]``|
| Solución de ejemplo | [Proyecto ¡Que aproveche!](https://makecode.com/_WM31H3Uur331) |

#### 4. Bajo el mar

| Actividad | Bajo el mar (8 min) |
|---|---|
| ![Vista previa de Bajo el mar](/static/skillmap/shark/shark4.gif) | A partir del nivel anterior, este nivel combina diseño y generación automática para crear un entorno marino único para tu tiburón. |
| Bloques usados | ``[scene.setBackgroundImage(img`.`)]``<br/>``[for (let index = 0; index < 10; index++) {}]``<br/>``[myDecor = sprites.create(img`.`,)]``<br/>``[let myDecor: Sprite = null; myDecor.setPosition(randint())]`` |
| Solución de ejemplo | [Proyecto Bajo el mar](https://makecode.com/_2D9JL6Rm36yC) |


#### 5. Anima tu juego

| Actividad | Anima tu juego (15+ min) |
|---|---|
| ![Vista previa de Anima tu juego](/static/skillmap/shark/shark4a.gif) | ¡Anima tus sprites para que el juego tenga más vida! |
| Bloques usados | _Ninguno_ |
| Solución de ejemplo | – |



##### Ideas para ampliar el juego

Cuando el alumnado haya trabajado en «Anima tu juego», le recomendamos planificar cómo quiere adaptar este juego a sus propios intereses. Estas preguntas pueden ayudar:

- ¿Qué actividad me gusta especialmente? ¿Qué me dice eso sobre quién debería ser mi personaje principal?
- ¿Qué necesito para esa actividad? ¡Sustituye la comida de los peces por esas cosas!
- ¿En qué entorno suelo hacer esa actividad? ¡Sustituye el fondo por algo parecido!

¡No olvides guardar esta actividad en tus proyectos y seguir construyendo!
