# Sobre ¡Aventura en el zoo! en los juegos arcade

**Una página para docentes y familias**

**¡Aventura en el zoo!** es una introducción a la programación con bloques para jóvenes estudiantes. El mapa de habilidades recorre pasos básicos de diseño de juegos narrativos, entre ellos: movimiento, azar, posicionamiento y la creación y eliminación de elementos.

En esta serie de actividades, el alumnado aprovecha las posibilidades de la programación para gestionar un zoo. Este mapa de habilidades es adecuado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando. Con instrucciones paso a paso, se centran en proyectos sobre movimiento e interacción.

Esta propuesta está diseñada para alumnado de entre 11 y 15 años e incluye un total de 6 tutoriales (unos 49 minutos de clase), que se pueden repartir en una o dos sesiones. Al final del itinerario de aprendizaje, el alumnado recibe un certificado de participación.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| Primer día | 5 | Introducción | Diseño de sprites, movimiento, navegación |
| En tierra | 8 | Historia | Diseño de sprites, movimiento, números aleatorios |
| En el mar | 8 | Historia | Diseño de sprites, movimiento, números aleatorios, bucles |
| Pingüinos | 9 | Historia | Depuración, posicionamiento |
| Alimenta al panda | 9 | Historia | Eventos, números aleatorios, movimiento, eliminación de elementos |
| Eclosión de codornices | 10 | Historia | Eventos, eliminación de elementos, duplicación |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones tal y como se describen. No incluyen el tiempo para diseñar sprites. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Durante ¡Aventura en el zoo!, el alumnado diseña su propio personaje de cuidador o cuidadora, crea recintos y cuida de los animales. Para ello aplica conceptos de informática y de diseño de juegos, por ejemplo:

#### Conceptos de informática

- Entradas del usuario
- Bucles
- Eventos

#### Conceptos de diseño de juegos

- Diseño de sprites
- Coordenadas
- Velocidad
- Puntuación
- Azar
- Efectos

#### 1. Primer día

| Actividad | Primer día (3 min) |
|---|---|
| ![Vista previa de Primer día](/static/skillmap/zoo/activity1.png) | Diseña tu personaje de cuidador o cuidadora y muévelo por ahí. |
| Bloques principales usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[controller.moveSprite(miSprite)]``<br/> ``[scene.cameraFollowSprite(miSprite)]``|
| Solución propuesta | [Proyecto Primer día](https://makecode.com/_UrRYAkLCjTW7) |

#### 2. En tierra

| Actividad | En tierra (6 min) |
|---|---|
| ![Vista previa de En tierra](/static/skillmap/zoo/activity2.png) | Diseña un recinto para animales en tierra. |
| Bloques principales usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[let miSprite: Sprite=null; miSprite.setVelocity(randint(), randint())]``<br/>``[let miSprite: Sprite=null; miSprite.setBounceOnWall(true)]`` |
| Solución propuesta | [Proyecto En tierra](https://makecode.com/_TeKEE8W21eXa) |

#### 3. En el mar

| Actividad | En el mar (6 min) |
|---|---|
| ![Vista previa de En el mar](/static/skillmap/zoo/activity2-2.png) | Diseña un recinto acuático con varios animales de la misma especie. |
| Bloques principales usados | ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[let miSprite: Sprite=null; miSprite.vx = 0]``<br/>``[let miSprite: Sprite=null; miSprite.setBounceOnWall(true)]``<br/>``[let miSprite: Sprite=null; miSprite.y = randint()]``<br/>``[for (let index = 0; index < 4; index++) {}]`` |
| Solución propuesta | [Proyecto En el mar](https://makecode.com/_beDHXiLcj8dk) |

#### 4. Pingüinos

| Actividad | Pingüinos (5 min) |
|---|---|
| ![Vista previa de Pingüinos](/static/skillmap/zoo/activity3.png) | Esta actividad muestra cómo encontrar y corregir errores de posición en el código. |
| Bloques principales usados | ``[let penguin = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[let miSprite: Sprite=null; miSprite.x = 0]`` |
| Solución propuesta | [Proyecto Pingüinos](https://makecode.com/_7FETiTYJiKq8) |

#### 5. Alimenta al panda

| Actividad | Alimenta al panda (10 min) |
|---|---|
| ![Vista previa de Alimenta al panda](/static/skillmap/zoo/activity4.png) | Haz aparecer bambú y lleva al panda hasta él para que se lo coma. |
| Bloques principales usados | ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[let miSprite = sprites.create(img`.`, SpriteKind.Food)]``<br/>``[let miSprite: Sprite=null; miSprite.setPosition(randint(), randint())]``<br/>``[let panda: Sprite=null; panda.follow(miSprite)]``<br/>``[sprites.onOverlap()]``<br/>``[let otroSprite: Sprite=null; otroSprite.destroy(effects.disintegrate, 0)]``|
| Solución propuesta | [Proyecto Alimenta al panda](https://makecode.com/_8AoUX74TK1Rr) |

#### 6. Eclosión de codornices

| Actividad | Eclosión de codornices (6 min) |
|---|---|
| ![Vista previa de Eclosión de codornices](/static/skillmap/zoo/activity5.png) | Usa código para llevar a todas las codornices y sus huevos al corral. |
| Bloques principales usados | ``[sprites.onOverlap()]``<br/>``[let otroSprite: Sprite=null; otroSprite.follow(miSprite)]``<br/>``[scene.onOverlapTile())]``<br/>``[let sprite: Sprite=null; sprite.destroy()]`` |
| Solución propuesta | [Proyecto Eclosión de codornices](https://makecode.com/_UC93YfEEVEgq) |

##### Ideas para seguir desarrollando

Después de Eclosión de codornices, el alumnado puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS» en cualquier módulo. Así se abre el juego correspondiente en una ventana con la caja de herramientas completa. Aquí tienes algunos cambios que pueden probar:

- _[En tierra/En el mar]_ Añadir otro sprite con su propio patrón de movimiento
- _[En el mar]_ Cambiar las velocidades para que cada sprite se mueva a una velocidad distinta
- _[En el mar]_ Hacer que los sprites se den la vuelta al chocar con una pared
- _[Alimenta al panda]_ Hacer que el panda siga andando después de comer
- _[Alimenta al panda]_ Crear otro panda
- _[Eclosión de codornices]_ Hacer el juego más fácil (por ejemplo, haciendo que el guante se mueva más rápido)
