# Sobre el curso de iniciación a los juegos arcade

**Una página para docentes y familias**

El **curso de iniciación a los juegos arcade** presenta los tipos de bloques de código más usados en MakeCode Arcade.

En esta serie de actividades, el alumnado crea sus primeros juegos digitales con MakeCode Arcade. Este curso está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando. Con instrucciones paso a paso, se centran en proyectos de 3 categorías distintas: [contar historias](#itinerario-de-contar-historias), [juegos de clics](#itinerario-del-juego-de-clics) y [juegos de recolección](#itinerario-del-juego-de-recoleccion).

Esta propuesta está diseñada para alumnado de entre 11 y 15 años e incluye un total de 11 tutoriales (unos 145 minutos de clase), repartidos en 5 sesiones. Al final de cada itinerario de aprendizaje, el alumnado recibe un certificado de participación.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| **Día 1**           |          |           |              |
| Conoce MakeCode Arcade (opcional) | 12 | Introducción | Introducción a la interfaz, bloques básicos, eventos |
| Tarjeta de felicitación | 10 | Historia | Diseño gráfico, música |
| Una felicitación más grande | 10 | Historia | Diseño gráfico, música, eventos |
| **Día 2**           |          |           |              |
| Contar chistes   |30 | Historia | Contar historias, eventos |
| **Día 3**           |          |           |              |
| Juego de clics    |10  | Juego de clics | Eventos, puntuación, temporizador |
| Pulsa el botón   |10 | Juego de clics | Animación, argumentos, eventos |
| Superestrella de los clics   |7  | Juego de clics | Proyectiles, números aleatorios, eventos |
| **Día 4**           |          |           |              |
| Manada de dinos      | 10       | Juego de recolección | Bucles, proyectiles, números aleatorios |
| ¡Salva a los bebés dinosaurio! | 12   | Juego de recolección | Colisiones, variables, temporizador |
| **Día 5**  |          |           |              |
| Esquiva el tráfico | 14 | Juego de recolección | Proyectiles, números aleatorios, variables |
| ¡Dales vida! | 20 | Juego de recolección | Diseño gráfico, bucles |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones tal y como se describen. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el curso de iniciación a los juegos arcade, el alumnado habrá conocido todos los elementos que necesita para crear con éxito sus propios juegos arcade con MakeCode Arcade.

En concreto, trabaja los siguientes temas:

#### Conceptos de informática

- Eventos y flujo del programa
- Entradas del usuario
- Bucles
- Variables
- Eventos

#### Conceptos de diseño de juegos

- Contar historias
- Sprites y proyectiles
- Diseño, sonidos y efectos
- Coordenadas
- Velocidad
- Puntuación
- Condiciones de victoria/derrota
- Azar
- Animación

### Itinerario de contar historias

En este itinerario, el alumnado aprende a usar imágenes de fondo, música y cuadros de diálogo para crear proyectos creativos que transmitan un mensaje, cuenten un chiste o representen sus ideas.

#### 1. Tarjeta de felicitación

| Actividad | Tarjeta de felicitación (10 min) |
|---|---|
| ![Vista previa de Tarjeta de felicitación](/static/skillmap/map-info/greeting-card.png) | Diseña una tarjeta de felicitación sencilla para tus amigos y tu familia. |
| Bloques usados | **[On Start](/blocks/on-start)** <br/><br/> ``[scene.setBackgroundImage(img`.`)]``<br/>``[effects.confetti.startScreenEffect()]``<br/> ``[music.playMelody("", 120)]``|
| Solución propuesta | [Proyecto Tarjeta de felicitación](https://arcade.makecode.com/14885-64298-31361-79978) |

#### 2. Una felicitación más grande

| Actividad | Una felicitación más grande (10 min) |
|---|---|
| ![Vista previa de Una felicitación más grande](/static/skillmap/map-info/bigger-greeting.png) | Esta actividad amplía la actividad anterior, Tarjeta de felicitación.<br/>El alumnado añade texto que se muestra al pulsar un botón &nbsp;<br/>. |
| Bloques usados | ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[game.setDialogFrame(img`.`)]``<br/>``[game.setDialogTextColor(0)]``<br/>``[game.showLongText("", DialogLayout.Bottom)]`` |
| Solución propuesta | [Proyecto Una felicitación más grande](https://arcade.makecode.com/42444-68014-69780-79234) |

#### 3. Contar chistes

| Actividad | Contar chistes (30 min) |
|---|---|
| ![Vista previa de Contar chistes](/static/skillmap/map-info/joking-around.png) | Esta actividad presenta los personajes y los diálogos<br/>mientras el alumnado da vida a chistes cortos. |
| Bloques usados | ``[music.baDing.play()]``<br/>``[music.setVolume(20)]``<br/>``[game.splash("")]``<br/>``[sprites.create(img`.`).setPosition(0, 0)]``<br/>``[sprites.create(img`.`).startEffect(effects.spray)]``<br/>``[sprites.create(img`.`).setImage(img`.`)]``<br/>``[scene.cameraShake(4, 500)]`` |
| Solución propuesta | [Proyecto Contar chistes](https://arcade.makecode.com/87828-03702-46750-80177) |

##### Ideas para seguir desarrollando

Después de Contar chistes, el alumnado puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunos cambios que pueden probar:

- Añadir un segundo sprite para un chiste con más interacción
- Mover sprites o cambiar el fondo cada vez que se pulse el botón (A)
- Cambiar el proyecto para que ilustre un poema
- Usar lo aprendido para ilustrar un chiste o una historia más larga

### Itinerario del juego de clics

En este itinerario, el alumnado usa contenedores de eventos, sprites y proyectiles para crear un sencillo «juego de clics» que recibe entradas del usuario y realiza una acción. El reto consiste en pulsar el botón (A) lo más rápido posible antes de que se acabe el tiempo.

#### 1. Juego de clics

| Actividad | Juego de clics (10 min) |
|---|---|
| ![Vista previa de Juego de clics](/static/skillmap/map-info/clicker-game.png) | Crea un juego que dé puntos por cada clic. |
| Bloques usados | ``[info.startCountdown(10)]``<br/>``[info.changeScoreBy(1)]``<br/>``[info.onCountdownEnd(function () {})]``<br/>``[game.gameOver(true)]``|
| Solución propuesta | [Proyecto Juego de clics](https://arcade.makecode.com/12273-78408-58405-09625) |

#### 2. Pulsa el botón

| Actividad | Pulsa el botón (10 min) |
|---|---|
| ![Vista previa de Pulsa el botón](/static/skillmap/map-info/button-clicker.png) | Este juego amplía el nivel anterior y añade un sprite animado<br/>que cambia al pulsar y soltar el botón (A). |
| Bloques usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[let power = 2]``|
| Solución propuesta | [Proyecto Pulsa el botón](https://arcade.makecode.com/77414-66317-99137-92560) |

#### 3. Superestrella de los clics

| Actividad | Superestrella de los clics (7 min) |
|---|---|
| ![Vista previa de Superestrella de los clics](/static/skillmap/map-info/clicking-superstar.png) | A partir del proyecto anterior, este nivel añade proyectiles<br/>que salen del botón en forma de estrellas cada vez que se pulsa. |
| Bloques usados | ``[sprites.create(img`.`, SpriteKind.Player).startEffect(effects.spray, 100)]`` |
| Solución propuesta | [Proyecto Superestrella de los clics](https://arcade.makecode.com/24852-02760-23597-83909) |

##### Ideas para seguir desarrollando

Después de Superestrella de los clics, el alumnado puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunos cambios que pueden probar:

- Mover el botón A abajo a la izquierda y añadir un botón B abajo a la derecha
- Poner un nuevo sprite en el podio: ¡algo muy especial!
- Cambiar el tema: en lugar de estrellas en el escenario, pájaros en un árbol

### Itinerario del juego de recolección

El alumnado trabaja con bloques de control de sprites, variables e instrucciones condicionales para construir un juego en el que Mamá Dino recoge a tantos bebés como puede mientras esquiva el tráfico.

#### 1. Manada de dinos

| Actividad | Manada de dinos (10 min) |
|---|---|
| ![Vista previa de Manada de dinos](/static/skillmap/map-info/dino-hoard.png) | Crea un fondo animado por el que viaja tu personaje protagonista en busca de bebés dinosaurio. |
| Bloques usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.moveSprite(sprites.create(img`.`), 0, 100)]``<br/>``[let random = randint(0, 10)]``<br/>``[let proyectil = sprites.createProjectileFromSide(img`.`, 0, 100)]``<br/>``[sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {})]``<br/>``[forever(function () {})]``<br/>``[sprites.create(img`.`).destroy()]`` |
| Solución propuesta | [Proyecto Manada de dinos](https://arcade.makecode.com/00050-04644-99185-20758) |


#### 2. ¡Salva a los bebés dinosaurio!

| Actividad | ¡Salva a los bebés dinosaurio! (12 min) |
|---|---|
| ![Vista previa de Salva a los bebés dinosaurio](/static/skillmap/map-info/save-baby-dinos.png) | Amplía la actividad anterior para que tu juego dé puntos al recoger dinosaurios. |
| Bloques usados | ``[scene.setBackgroundColor(0)]``<br/>``[scene.setBackgroundImage(img`.`)]``<br/>``[effects.blizzard.startScreenEffect()]``<br/>``[sprites.create(img`.`).setStayInScreen(true)]``|
| Solución propuesta | [Proyecto Salva a los bebés dinosaurio](https://arcade.makecode.com/21438-61170-25811-66074) |

#### 3. Esquiva el tráfico

| Actividad | Esquiva el tráfico (14 min) |
|---|---|
| ![Vista previa de Esquiva el tráfico](/static/skillmap/map-info/traffic-dodger.png) | Sigue desarrollando tu juego: los coches te quitan una vida si chocas con ellos. |
| Bloques usados | ``[sprites.create(img`.`).setKind(SpriteKind.Enemy)]``<br/>``[sprites.create(img`.`).y = 0]``|
| Solución propuesta | [Proyecto Esquiva el tráfico](https://arcade.makecode.com/76596-99011-88241-42675) |
 
#### 4. ¡Dales vida!

| Actividad | ¡Dales vida! (20 min) |
|---|---|
| ![Vista previa de ¡Dales vida!](/static/skillmap/map-info/animate-it.png) | ¡Mejora tu juego con animaciones que den vida a tus personajes! |
| Bloques usados | ``[info.changeLifeBy(1)]``|
| Solución propuesta | [Proyecto Dales vida](https://arcade.makecode.com/20377-15271-69070-26521) |

##### Ideas para seguir desarrollando

Después de ¡Dales vida!, el alumnado puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunos cambios que pueden probar:

- Hacer que la cámara tiemble cuando el dinosaurio choque con un coche
- Añadir otro sprite que dé más tiempo al recogerlo
- Añadir un sprite que dé vidas extra al recogerlo
- Cambiar la escena: en lugar de un dinosaurio en la carretera, un tiburón en el océano

### ¿Y ahora qué?

Al terminar el curso de iniciación a los juegos arcade, el alumnado puede continuar con estas actividades:

* Crea un explorador espacial
* Juego de plataformas con desplazamiento
