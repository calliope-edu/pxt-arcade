# Chispas al vuelo

**Una página para docentes y familias**

El mapa de habilidades **Chispas al vuelo** introduce conceptos básicos de diseño de juegos y de informática a través de un sencillo y divertido juego de «clics».

En estas actividades, el alumnado crea con MakeCode Arcade un juego de clics con 5 niveles. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

* [Ver la programación de aula para docentes](https://1drv.ms/w/s!AqsgsTyHBmRBoCHZ8rm2BKsISKS1?e=5xrAQl)
* [Ver las diapositivas](https://1drv.ms/p/s!AqsgsTyHBmRBn2pQnnku4yb7iYfa?e=tsFXRo)
* [Ver los materiales en OneDrive](https://1drv.ms/f/s!AqsgsTyHBmRBn2mMdQSkzSMTSCJg?e=pnPxYg)





La propuesta está diseñada para alumnado de entre 10 y 16 años e incluye un total de 3 tutoriales (unos 45 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización y una insignia.

|                 | Minutos* |  Conceptos clave |
| --------------- | -------- |  ------------ |
| Un montón de palos    |18  |  Sprites, eventos, efectos |
| Ganar y perder   |22 |  Sprites, ganar, perder |
<!--| Ponle movimiento   |15  |  Sonidos, texto, animaciones | -->


\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el mapa de habilidades **Chispas al vuelo**, el alumnado habrá conocido todos los elementos que necesita para crear con éxito su propio juego de clics con MakeCode Arcade, entre ellos:

#### Conceptos de informática

- Secuencias y algoritmos
- Eventos
- Entradas del usuario

<!--
- Funciones
- Condicionales
- Variables
-->


#### Conceptos de diseño de juegos

- Sprites
- Diseño, sonidos y efectos
- Temporizador
- Puntuación
- Condiciones para ganar y perder



#### 1. Un montón de palos

| Actividad | Un montón de palos (18 min) |
|---|---|
| ![Vista previa de Un montón de palos](/static/skillmap/sparks/sparks1.gif) | Conoce MakeCode Arcade y añade a tu proyecto un sprite de hoguera. |
| Bloques usados |  ``[scene.setBackgroundImage(img`.`)]`` <br/> ``[let kindling = sprites.create(img`.`, SpriteKind.Player)]`` <br/> ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]`` <br/> ``[info.changeScoreBy(1)]`` <br/> ``[let kindling: Sprite = null; kindling.startEffect(effects.fire, 500)]``|
| Solución de ejemplo | [Proyecto Un montón de palos](https://makecode.com/_PXrdTU93ig45) |

#### 2. Ganar y perder

| Actividad | Ganar y perder (12 min) |
|---|---|
| ![Vista previa de Ganar y perder](/static/skillmap/sparks/sparks2.gif) | Añade a tu juego condiciones para ganar y perder usando eventos. |
| Bloques usados | <br/> ``[game.onUpdateInterval(1000, function () {}]`` <br/>``[info.changeScoreBy(1)]`` <br/> ``[info.onScore(30, function () {})]`` <br/> ``[game.setGameOverScoringType(game.ScoringType.LowScore) ]`` <br/> ``[info.setScore(0)]`` <br/> ``[game.gameOver(true)]``|
| Solución de ejemplo | [Proyecto Ganar y perder](https://makecode.com/_KkM6gg0fEevk) |


<!--
#### 3. Ponle movimiento

| Actividad | Ponle movimiento (15 min) |
|---|---|
| ![Vista previa de Ponle movimiento](/static/skillmap/sparks/sparks3.gif) | ¡Mejora tu juego con sonidos y animaciones! |
| Bloques usados | ``[music.knock.play()]`` <br/> ``[animation.runImageAnimation(myHammer,assets.animation`hammerAnimation`,50,false)})]`` <br/>``[carnival.addLabelTo("Sparks Flying", carnival.Areas.Bottom))]`` |
| Solución de ejemplo | [Proyecto Ponle movimiento](https://makecode.com/_PCKW94TVLMpA) |


#### 4. Juega con amigos

| Actividad | Ponle movimiento (15 min) |
|---|---|
| ![Vista previa de Juega con amigos](/static/skillmap/sparks/sparks4.gif) | ¡Con unos pocos cambios sencillos, en un momento estarás jugando a pillar! |
| Bloques usados | ``[game.showLongText(" ", DialogLayout.Center)]`` <br/> ``[carnival.startCountdownGame(15, carnival.WinTypes.Multi)]`` <br/>``[simplified.checkMoleEscape(mp.playerSelector(mp.PlayerNumber.Two), 1)]`` |
| Solución de ejemplo | [Proyecto Juega con amigos](https://makecode.com/_Hvte8pVtoDft) |

-->




##### Ideas para ampliar el juego

Cuando el alumnado haya terminado **Chispas al vuelo**, puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunas ampliaciones que pueden probar:

- Sustituir la escena por algo nuevo, por ejemplo una fuente en Grecia o una nube de lluvia
- Convertirlo en un juego para dos personas, en el que una hace de fuego y la otra de aspersor
- Añadir efectos de sonido y/o música de fondo


### ¿Y ahora qué?

Al terminar el mapa de habilidades **Chispas al vuelo**, el alumnado puede continuar con estas actividades:

* [Salva la galaxia](https://arcade.makecode.com/--skillmap#docs:/skillmap/galaxy)
* [¡Día del pavo!](https://arcade.makecode.com/--skillmap#docs:/skillmap/turkey)




```package
arcade-carnival=github:microsoft/arcade-carnival
arcade-storytelling=github:microsoft/arcade-storytelling
arcade-text=github:microsoft/arcade-text
sparks=github:kiki-lee/sparks#v0.0.4
```
