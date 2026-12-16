# Sobre «Salva la galaxia» en los juegos arcade

**Una página para docentes y familias**

**Salva la galaxia** ofrece al alumnado una guía para desarrollar juegos con bloques. Este mapa de habilidades recorre conceptos de desarrollo de juegos de nivel inicial e intermedio y los presenta de forma accesible para principiantes.

En estas actividades, el alumnado usa el poder de la programación para crear un juego espacial al estilo de Galaga. La NASA necesita ayuda para actualizar satélites. ¿Conseguirán actualizar 20 antes de que los asteroides destruyan su nave?

Nuestras instrucciones paso a paso están escritas para personas con poca experiencia programando, pero se dirigen a estudiantes que ya leen con soltura.

La propuesta está diseñada para alumnado de entre 12 y 18 años e incluye un total de 3 tutoriales (unos 60 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* | Tipo de juego | Conceptos clave |
| --------------- | -------- | --------- | ------------ |
| **Unidad 1**           |          |           |              |
| Prepara tu nave | 25 | Introducción | Velocidad, movimiento |
| ¡La comunicación lo es todo! | 15 | Proyectil | Eventos, proyectiles, colisiones |
| Ahora se pone peligroso | 20 | Proyectil | Eventos, azar, animación, puntuación, vidas |

\* Los minutos son estimaciones y se refieren a las instrucciones tal y como están. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código ya escrito. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Mientras trabaja en «Salva la galaxia», el alumnado construye un entorno galáctico en el que puede enviar proyectiles de información, esquivar asteroides, ganar puntos y perder vidas. Para ello aplica distintos conceptos de informática y de diseño de juegos.

En concreto, trabaja los siguientes temas:

#### Conceptos de informática

- Bucles
- Eventos
- Variables

#### Conceptos de diseño de juegos

- Velocidad
- Proyectiles
- Efectos
- Azar
- Puntuación
- Destrucción
- Animación
- Posicionamiento
- Mostrar texto
- Diseño de sprites



#### 1. Prepara tu nave

| Actividad | Prepara tu nave (25 min) |
|---|---|
| ![Vista previa de Prepara tu nave](/static/skillmap/galaxy/galaxy1.gif) | Prepara tu nave espacial y el fondo galáctico. |
| Bloques usados | ``[scene.setBackgroundImage(img`.`)]``<br/>``[scroller.scrollBackgroundWithSpeed()]``<br/> ``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[let miSprite: Sprite=null; controller.moveSprite(miSprite)]``<br/>``[let miSprite: Sprite=null; miSprite.setStayInScreen(true)]``|
| Solución de ejemplo | [Proyecto Prepara tu nave](https://makecode.com/_RbcKJ1Lo2LmT) |

#### 2. ¡La comunicación lo es todo!

| Actividad | ¡La comunicación lo es todo! (15 min) |
|---|---|
| ![Vista previa de ¡La comunicación lo es todo!](/static/skillmap/galaxy/galaxy2.gif) | Equipa tu nave con proyectiles y efectos especiales. |
| Bloques usados | ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[proyectil = sprites.createProjectileFromSprite(img`.`, miSprite, 0, 0)]``<br/>``[let proyectil: Sprite=null; proyectil.startEffect(effects.fire, 100)]`` <br/>``[info.changeLifeBy()]`` |
| Solución de ejemplo | [Proyecto ¡La comunicación lo es todo!](https://makecode.com/_gU3XY18mw6k9) |

#### 3. Ahora se pone peligroso

| Actividad | Ahora se pone peligroso (20 min) |
|---|---|
| ![Vista previa de Ahora se pone peligroso](/static/skillmap/galaxy/galaxy3.gif) | Añade a tu juego enemigos, su comportamiento y su destrucción. |
| Bloques usados | ``[controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[let miSprite: Sprite=null; proyectil = sprites.createProjectileFromSprite(img`.`, miSprite, 0, 0)]``<br/>``[let proyectil: Sprite=null; proyectil.startEffect()]``<br/>``[sprites.onOverlap()]``<br/>``[let sprite: Sprite=null; sprite.destroy(effects.ashes, 0)]``<br/>``[let otroSprite: Sprite=null; otroSprite.destroy()]``<br/>``[info.changeScoreBy()]`` |
| Solución de ejemplo | [Proyecto Ahora se pone peligroso](https://makecode.com/_VuJha6i1FeWT) |



##### Ideas para ampliar el juego

Cuando el alumnado haya terminado el último nivel, puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunas ampliaciones que pueden probar:

- Añadir código que destruya los satélites cuando los golpee un asteroide
- Añadir otro tipo de enemigo
- Añadir una extensión de barras de estado (vidas, PV) que se muestre al empezar
- Añadir otro nivel al juego


```package
arcade-background-scroll=github:microsoft/arcade-background-scroll/
pxt-status-bar=github:jwunderl/pxt-status-bar
```
