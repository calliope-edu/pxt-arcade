# Sobre el mapa de habilidades «Concurso de talentos»

**Una página para docentes y familias**

El **Concurso de talentos** introduce conceptos sencillos de diseño de juegos y de informática.

En esta serie de actividades, el alumnado crea un sencillo juego de clics con MakeCode Arcade. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

Diseñada para alumnado de entre 9 y 12 años, esta propuesta incluye un total de 4 tutoriales (unos 50 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización y una insignia.

|                 | Minutos* |  Conceptos clave |
| --------------- | -------- |  ------------ |
| Bienvenidos al espectáculo    |15  |  Eventos, temporizador |
| Al público   |10 |  Animación, eventos |
| La mayor estrella   |15  |  Proyectiles, números aleatorios, eventos |
| Rosas para las estrellas   |10  |  Proyectiles, números aleatorios, eventos |


\* Los minutos son orientativos y se refieren al tiempo necesario para seguir las instrucciones. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el Concurso de talentos, el alumnado habrá conocido todos los elementos que necesita para crear su propio juego de clics con MakeCode Arcade.

En concreto, conocerá los siguientes temas:

#### Conceptos de informática

- Eventos y flujo del programa
- Entradas del usuario
- Variables
- Listas/arrays


#### Conceptos de diseño de juegos

- Sprites y proyectiles
- Diseño, sonidos y efectos
- Puntuación del juego
- Condiciones para ganar o perder
- Azar
- Animación



#### 1. Bienvenidos al espectáculo

| Actividad | Bienvenidos al espectáculo (15 min) |
|---|---|
| ![Vista previa de Bienvenidos al espectáculo](/static/skillmap/star/star1.gif) | Crea un juego con animales con talento y da puntos por cada clic. |
| Bloques usados | ``[info.startCountdown(10)]``<br/>``[info.changeScoreBy(1)]``<br/>``[info.onCountdownEnd(function () {})]``<br/>``[game.gameOver(true)]``|
| Solución propuesta | [Proyecto Bienvenidos al espectáculo](https://makecode.com/_d6TdD8VYPX1U) |

#### 2. Al público

| Actividad | Al público (10 min) |
|---|---|
| ![Vista previa de Al público](/static/skillmap/star/star2.gif) | Este juego amplía el nivel anterior y añade un sprite animado del público<br/>que cambia al pulsar y soltar el botón (A). |
| Bloques usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``|
| Solución propuesta | [Proyecto Al público](https://makecode.com/_WY823cfoyTwj) |

#### 3. La mayor estrella

| Actividad | La mayor estrella (15 min) |
|---|---|
| ![Vista previa de La mayor estrella](/static/skillmap/star/star3.gif) | A partir del proyecto anterior, este nivel añade proyectiles que<br/>salen del público en forma de estrellas cada vez que se pulsa un botón. |
| Bloques usados | ``[sprites.create(img`.`, SpriteKind.Player).startEffect(effects.spray, 100)]`` |
| Solución propuesta | [Proyecto La mayor estrella](https://makecode.com/_3gs2oWTCHXuw) |


#### 4. Rosas para las estrellas

| Actividad | Rosas para las estrellas (15 min) |
|---|---|
| ![Vista previa de Rosas para las estrellas](/static/skillmap/star/star4.gif) | A partir del proyecto anterior, este nivel usa un array en segundo plano para cubrir a la estrella de estrellas y rosas. |
| Bloques usados | ``[let proyectil = sprites.createProjectileFromSprite([img`.`, img`.`]._pickRandom(), clapping, randint(-100, 100), randint(-50, -100))]`` |
| Solución propuesta | [Proyecto Rosas para las estrellas](https://makecode.com/_aK1XDbamoH20) |


##### Ideas para seguir desarrollando

Al terminar el Concurso de talentos, el alumnado puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Pueden probar estos cambios:

- Sustituir los animales del público por una fila de manos que aplauden
- Subir un nuevo sprite al escenario. ¿Quién podría ser la estrella?
- Añadir más cosas que el público pueda lanzar, como confeti o corazones


### ¿Y ahora qué?

Al terminar el Concurso de talentos, el alumnado puede continuar con estas actividades:

* [Salva a los bebés dinosaurio](https://arcade.calliope.cc/skillmap#docs:/skillmap/dino)
* [Salto en la jungla](https://arcade.calliope.cc/skillmap#docs:/skillmap/jungle)
