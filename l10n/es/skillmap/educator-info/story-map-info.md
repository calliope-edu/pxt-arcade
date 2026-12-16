# Sobre el mapa de habilidades «Lleno de historias»

**Una página para docentes y familias**

El mapa de habilidades **Lleno de historias** presenta los tipos de bloques de código más habituales de MakeCode Arcade.

En estas actividades, el alumnado crea proyectos narrativos creativos con MakeCode Arcade. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando. Con ayuda de instrucciones paso a paso, trabajan en proyectos que van desde tarjetas de felicitación y chistes hasta relatos cortos completos.

La propuesta está diseñada para alumnado de entre 10 y 15 años e incluye un total de 4 tutoriales (unos 120 minutos de clase), repartidos en 3 sesiones. Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| **Día 1**           |          |           |              |
| Tarjeta de felicitación | 15 | Historia | Diseño gráfico, efectos |
| Una felicitación más grande | 15 | Historia | Diseño gráfico, música, eventos |
| **Día 2**           |          |           |              |
| Contar chistes   | 45 | Historia | Narración, sonidos, eventos |
| **Día 3**           |          |           |              |
| La historia más corta    | 45  | Historia | Narración, música, eventos |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. Recomendamos reservar tiempo adicional para la planificación, la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el mapa de habilidades **Lleno de historias**, el alumnado habrá conocido todos los elementos que necesita para crear con éxito sus primeros proyectos con MakeCode Arcade.

En concreto, trabaja los siguientes temas:

#### Conceptos de informática

- Eventos y flujo del programa
- Entradas del usuario
- Valores

#### Conceptos de diseño de juegos

- Contar historias
- Sprites
- Diseño gráfico
- Sonidos y música
- Efectos


### Itinerario «Contar historias»

En este itinerario, el alumnado aprende a usar imágenes de fondo, música y cuadros de diálogo para crear proyectos creativos que transmitan un mensaje, cuenten un chiste o representen sus ideas.

#### 1. Tarjeta de felicitación

| Actividad | Tarjeta de felicitación (15 min) |
|---|---|
| ![Vista previa de Tarjeta de felicitación](/static/skillmap/map-info/greeting-card.png) | Diseña una tarjeta de felicitación sencilla para tus amigos y tu familia. |
| Bloques usados | ``[scene.setBackgroundImage(img`.`)]`` <br/> ``[effects.confetti.startScreenEffect()]``|
| Solución de ejemplo | [Proyecto Tarjeta de felicitación](https://arcade.makecode.com/S21073-89960-25393-61916) |

#### 2. Una felicitación más grande

| Actividad | Una felicitación más grande (15 min) |
|---|---|
| ![Vista previa de Una felicitación más grande](/static/skillmap/map-info/bigger-greeting.png) | Esta actividad amplía la actividad anterior, «Tarjeta de felicitación».<br/>El alumnado añade texto que se muestra al pulsar un botón &nbsp;<br/>. |
| Bloques usados | ``[carnival.addLabelTo("", carnival.Areas.Top, 2)]`` <br/> ``[music.play(music.createSong()music.PlaybackMode.LoopingInBackground)]`` <br/> ``[music.setVolume(20)]``<br/> ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]`` <br/> ``[game.setDialogFrame(img`.`)]`` <br/> ``[game.setDialogTextColor(0)]`` <br/> ``[game.showLongText("", DialogLayout.Bottom)]`` |
| Solución de ejemplo | [Proyecto Una felicitación más grande](https://arcade.makecode.com/S38456-47249-27054-15853) |

#### 3. Contar chistes

| Actividad | Contar chistes (45 min) |
|---|---|
| ![Vista previa de Contar chistes](/static/skillmap/map-info/joking-around.png) | Esta actividad presenta al alumnado los personajes y los diálogos<br/>mientras da vida a sus chistes favoritos. |
| Bloques usados | ``[game.showLongText("", DialogLayout.Top)]`` <br/> ``[game.splash("")]`` <br/> ``[sprites.create(img`.`).setPosition(0, 0)]`` <br/> ``[effects.bubbles.startScreenEffect()]`` <br/> ``[sprites.create(img`.`).setImage(img`.`)]`` <br/> ``[scene.cameraShake(4, 500)]`` <br/> ``[animation.runImageAnimation()]``|
| Solución de ejemplo | [Proyecto Contar chistes](https://arcade.makecode.com/S05893-52939-88219-32873) |


#### 4. La historia más corta

| Actividad | La historia más corta (45 min) |
|---|---|
| ![Vista previa de La historia más corta](/static/skillmap/map-info/short-story.png) | En esta actividad, el alumnado puede dejar volar su creatividad <br/> creando relatos cortos para compartir con sus amigos. |
| Bloques usados | ``[music.play(music.createSong()music.PlaybackMode.LoopingInBackground)]`` <br/> ``[music.setVolume(20)]`` <br/> ``[scene.setBackgroundImage()]`` <br/> ``[effects.bubbles.startScreenEffect()]`` |
| Solución de ejemplo | [Proyecto La historia más corta](https://arcade.makecode.com/S33219-62880-94664-42434) |


##### Ideas para ampliar el juego

Cuando el alumnado haya terminado **La historia más corta**, puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunas ampliaciones que pueden probar:

- Añadir sprites que se muevan o cambien cada vez que se pulse el botón (A)
- Reproducir un efecto de sonido cada vez que se pase de página
- Añadir elementos animados para dar énfasis


### ¿Y ahora qué?

Al terminar el mapa de habilidades **Lleno de historias**, el alumnado puede continuar con estas actividades:

* [Concurso de talentos](https://arcade.calliope.cc/skillmap#docs:/skillmap/star)
* [¡Día del pavo!](https://arcade.calliope.cc/skillmap#docs:/skillmap/turkey)



```package
carnival=github:microsoft/arcade-carnival#v0.0.7
```
