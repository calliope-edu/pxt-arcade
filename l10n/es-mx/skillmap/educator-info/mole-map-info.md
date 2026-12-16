# Golpea al topo

**Una página para docentes y familias**

El mapa de habilidades **Golpea al topo** introduce conceptos sencillos de diseño de juegos y de informática a través de un ambiente de feria divertido y conocido.

En estas actividades, el alumnado crea con MakeCode Arcade un juego sencillo en el que se persigue a un topo. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

La propuesta está diseñada para alumnado de entre 8 y 13 años e incluye un total de 3 tutoriales (unos 45 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización y una insignia.

|                 | Minutos* |  Conceptos clave |
| --------------- | -------- |  ------------ |
| A la caza del topo    |18  |  Sprites, eventos, temporizador |
| Hora del martillo   |12 |  Sprites, superposiciones, eventos |
| Ponle movimiento   |15  |  Sonido, texto, animaciones |


\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar "Golpea al topo", el alumnado habrá conocido todos los elementos que necesita para crear con éxito su propio juego de clics con MakeCode Arcade, entre ellos:

#### Conceptos de informática

- Secuencias y algoritmos
- Eventos
- Entradas del usuario


#### Conceptos de diseño de juegos

- Sprites
- Diseño, sonidos y efectos
- Colisión / superposición
- Temporizador de cuenta regresiva
- Puntaje
- Condiciones para ganar y perder
- Animación



#### 1. A la caza del topo

| Actividad | A la caza del topo (18 min) |
|---|---|
| ![Vista previa de A la caza del topo](/static/skillmap/mole/mole1.gif) | Conoce MakeCode Arcade y añade a tu proyecto un sprite de personaje que se mueve. |
| Bloques usados |  ``[scene.setBackgroundImage(img`.`)]`` <br/> ``[let miSprite = sprites.create(img`.`, SpriteKind.Enemy)]`` <br/> ``[game.onUpdateInterval(1000, function () {}]``|
| Solución de ejemplo | [Proyecto A la caza del topo](https://makecode.com/_4WPAes5LMe9z) |

#### 2. Hora del martillo

| Actividad | Hora del martillo (12 min) |
|---|---|
| ![Vista previa de Hora del martillo](/static/skillmap/mole/mole2.gif) | ¡Añade un martillo de goma para golpear al topo y ganar puntos! |
| Bloques usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]`` <br/> ``[simplified.moveToRandomHoleOnGrid(myMole)]`` <br/> ``[simplified.moveOnlyOnscreenWithArrows(myHammer, simplified.Speeds.Fast)]`` <br/> ``[sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite, otroSprite) {})]`` <br/> ``[carnival.startCountdownGame(15, carnival.WinTypes.Score)]`` <br/> ``[info.changeScoreBy(1)]`` |
| Solución de ejemplo | [Proyecto Hora del martillo](https://makecode.com/_3kzWrvbA51PL) |

#### 3. Ponle movimiento

| Actividad | Ponle movimiento (15 min) |
|---|---|
| ![Vista previa de Ponle movimiento](/static/skillmap/mole/mole3.gif) | ¡Añade sonido y animación para darle brillo a tu juego! |
| Bloques usados | ``[music.knock.play()]`` <br/> ``[animation.runImageAnimation(myHammer,assets.animation`hammerAnimation`,50,false)})]`` <br/>``[carnival.addLabelTo("Whack-the-Mole", carnival.Areas.Bottom))]`` |
| Solución de ejemplo | [Proyecto Ponle movimiento](https://makecode.com/_PCKW94TVLMpA) |


#### 4. Juega con amigos

| Actividad | Juega con amigos (15 min) |
|---|---|
| ![Vista previa de Juega con amigos](/static/skillmap/mole/mole4.gif) | ¡Con unos pocos cambios sencillos, en un momento estarás jugando a pillar! |
| Bloques usados | ``[game.showLongText(" ", DialogLayout.Center)]`` <br/> ``[carnival.startCountdownGame(15, carnival.WinTypes.Multi)]`` <br/>``[simplified.checkMoleEscape(mp.playerSelector(mp.PlayerNumber.Two), 1)]`` |
| Solución de ejemplo | [Proyecto Juega con amigos](https://makecode.com/_Hvte8pVtoDft) |






##### Ideas para ampliar el juego

Cuando el alumnado haya terminado "Golpea al topo", puede volver al mapa de habilidades y hacer clic en "GUARDAR EN MIS PROYECTOS". Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunas ampliaciones que pueden probar:

- Sustituir el topo por otro personaje. ¡Prueba con un monstruo, un extraterrestre o una estrella!
- Animar al personaje cada vez que lo golpee el martillo de goma.
- Añadir música de fondo.


### ¿Y ahora qué?

Al terminar "Golpea al topo", el alumnado puede continuar con estas actividades:

* [Globos que explotan](https://arcade.calliope.cc/skillmap#docs:/skillmap/balloon)
* [Explorador espacial](https://arcade.calliope.cc/skillmap#docs:/skillmap/space)



```package
mole-images=github:microsoft/arcade-tutorial-extensions/mole-images#v0.0.11
carnival=github:microsoft/arcade-carnival
```
