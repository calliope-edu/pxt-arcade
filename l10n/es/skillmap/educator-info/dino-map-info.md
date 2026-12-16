# Sobre el mapa de habilidades «Salva a los bebés dinosaurio»

**Una página para docentes y familias**

El **mapa de habilidades «Salva a los bebés dinosaurio»** presenta los tipos de bloques de código más habituales de MakeCode Arcade.

En esta serie de actividades, el alumnado crea un juego de recolección en el que Mamá Dino esquiva el tráfico para salvar a sus bebés. Esta guía está pensada para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

Diseñada para alumnado de entre 11 y 15 años, esta propuesta incluye un total de 4 tutoriales (unos 105 minutos de clase), repartidos en 3 sesiones. Al final de cada itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| **Día 1**           |          |           |              |
| Manada de dinos      | 20       | Juego de recolección | Bucles, proyectiles, números aleatorios |
| ¡Salva a los bebés dinosaurio! | 25   | Juego de recolección | Colisiones, variables, temporizador |
| **Día 2**  |          |           |              |
| Esquiva el tráfico | 30 | Juego de recolección | Proyectiles, números aleatorios, variables |
| **Día 3**  |          |           |              |
| ¡Dale vida! | 30 | Juego de recolección | Diseño gráfico, bucles |

\* Los minutos son orientativos y se refieren al tiempo necesario para seguir las instrucciones. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el mapa de habilidades «Salva a los bebés dinosaurio», el alumnado habrá conocido todos los elementos que necesita para crear sus propios juegos arcade con MakeCode Arcade.

En concreto, conocerá los siguientes temas:

#### Conceptos de informática

- Eventos y flujo del programa
- Entradas del usuario
- Bucles
- Variables
- Eventos

#### Conceptos de diseño de juegos

- Sprites y proyectiles
- Diseño, sonidos y efectos
- Velocidad
- Puntuación del juego
- Condiciones para ganar o perder
- Azar
- Animación


### Itinerario del juego

El alumnado trabaja con bloques de control de sprites, variables e instrucciones condicionales para construir un juego en el que Mamá Dino recoge a tantos bebés como puede mientras esquiva el tráfico.

#### 1. Manada de dinos

| Actividad | Manada de dinos (10 min) |
|---|---|
| ![Vista previa de Manada de dinos](/static/skillmap/map-info/dino-hoard.png) | Crea un fondo animado por el que viaja tu sprite protagonista en busca de bebés dinosaurio. |
| Bloques usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.moveSprite(sprites.create(img`.`), 0, 100)]``<br/>``[let random = randint(0, 10)]``<br/>``[let proyectil = sprites.createProjectileFromSide(img`.`, 0, 100)]``<br/>``[sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {})]``<br/>``[forever(function () {})]``<br/>``[sprites.create(img`.`).destroy()]`` |
| Solución propuesta | [Proyecto Manada de dinos](https://arcade.makecode.com/00050-04644-99185-20758) |


#### 2. ¡Salva a los bebés dinosaurio!

| Actividad | ¡Salva a los bebés dinosaurio! (12 min) |
|---|---|
| ![Vista previa de Salva a los bebés dinosaurio](/static/skillmap/map-info/save-baby-dinos.png) | Amplía la actividad anterior y da puntos al recoger dinosaurios. |
| Bloques usados | ``[scene.setBackgroundColor(0)]``<br/>``[scene.setBackgroundImage(img`.`)]``<br/>``[effects.blizzard.startScreenEffect()]``<br/>``[sprites.create(img`.`).setStayInScreen(true)]``|
| Solución propuesta | [Proyecto Salva a los bebés dinosaurio](https://arcade.makecode.com/21438-61170-25811-66074) |

#### 3. Esquiva el tráfico

| Actividad | Esquiva el tráfico (14 min) |
|---|---|
| ![Vista previa de Esquiva el tráfico](/static/skillmap/map-info/traffic-dodger.png) | Añade a tu juego coches que te quitan una vida si chocas con ellos. |
| Bloques usados | ``[sprites.create(img`.`).setKind(SpriteKind.Enemy)]``<br/>``[sprites.create(img`.`).y = 0]``|
| Solución propuesta | [Proyecto Esquiva el tráfico](https://arcade.makecode.com/76596-99011-88241-42675) |

#### 4. ¡Dale vida!

| Actividad | ¡Dale vida! (20 min) |
|---|---|
| ![Vista previa de ¡Dale vida!](https://makecode.com/api/_VbY6wsJ643HV/thumb) | ¡Mejora tu juego con animaciones y da vida a tus personajes! |
| Bloques usados | ``[animation.runImageAnimation()]``|
| Solución propuesta | [Proyecto Dale vida](https://makecode.com/_VbY6wsJ643HV) |

##### Ideas para seguir desarrollando

Al terminar «¡Dale vida!», el alumnado puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Pueden probar estos cambios:

- Hacer que la cámara tiemble cuando el dinosaurio choque con un coche
- Añadir otro sprite que dé más tiempo al recogerlo
- Añadir un sprite que dé vidas extra al recogerlo
- Cambiar la escena: en lugar de un dinosaurio en la carretera, un tiburón en el océano

### ¿Y ahora qué?

Al terminar el mapa de habilidades «Salva a los bebés dinosaurio», el alumnado puede continuar con estas actividades:

* [Día del pavo](https://arcade.calliope.cc/skillmap#docs:/skillmap/turkey)
* [Salto en la jungla](https://arcade.calliope.cc/skillmap#docs:/skillmap/jungle)
