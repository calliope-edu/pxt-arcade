# Sobre «Carrera de monster trucks»

**Una página para docentes y familias**

El mapa de habilidades **Carrera de monster trucks** usa bloques de código sencillos y extensiones de MakeCode Arcade para poner en práctica conceptos básicos de juegos.

En estas actividades cortas ... Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

La propuesta está diseñada para alumnado de entre 10 y 16 años e incluye un total de 3 tutoriales (unos 35 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* |  Conceptos clave |
| --------------- | -------- | ------------ |
| ¡Preparados, listos, ya! | 9 | Movimiento, sprites |
| Por encima y por debajo | 11 | Eventos, fin del juego |
| Todavía más (opcional) | 15 | Animación, mapas de teselas |


\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código ya escrito. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje 

Al terminar «Carrera de monster trucks», el alumnado habrá trabajado los siguientes temas:

- Eventos
- Variables
- Mapas de teselas
- Movimiento
- Colisiones
- Animación
- Sonidos

### Proyectos

A lo largo de estos proyectos, el alumnado construye paso a paso un juego en el que ...

```package
pxt-forest-special=github:kiki-lee/forest-special/
```

#### 1. ¡Preparados, listos, ya!
| Actividad | ¡Preparados, listos, ya! (7 min) |
|---|---|
| ![Vista previa de ¡Preparados, listos, ya!](https://makecode.com/api/_biY17aMhFFpJ/thumb) | Elige un camión y arranca.  |
| Bloques usados | ``[let truck = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[let truck: Sprite=null; truck.ay = 500]`` <br/> ``[let truck: Sprite=null;truck.vx = 100]``<br/>``[let truck: Sprite=null; scene.cameraFollowSprite(miSprite)]`` |
| Solución de ejemplo | [Proyecto ¡Preparados, listos, ya!](https://makecode.com/_biY17aMhFFpJ) |

#### 2. Por encima y por debajo
| Actividad | Por encima y por debajo (8 min) |
|---|---|
| ![Vista previa de Por encima y por debajo](https://makecode.com/api/_FYseeH2FhhHR/thumb) | Añade la posibilidad de saltar, ganar y perder.  |
| Bloques usados | ``[scene.onOverlapTile()]``<br/>``[game.gameOver(true)]`` |
| Solución de ejemplo | [Proyecto Por encima y por debajo](https://makecode.com/_FYseeH2FhhHR) |

#### 3. Todavía más (opcional)
| Actividad | Todavía más (opcional) (10 min) |
|---|---|
| ![Vista previa de Todavía más](https://makecode.com/api/_1yfTMtFAe5yC/thumb) | ¡Añade animación y sonido a tu proyecto!  |
| Bloques usados | ``[animation.runImageAnimation()]``<br/>``[music.play(music.melodyPlayable(music.knock), music.PlaybackMode.InBackground)]`` |
| Solución de ejemplo | [Proyecto Todavía más](https://makecode.com/_1yfTMtFAe5yC) |



##### Ideas para ampliar el juego

Mientras el alumnado trabaja en **Todavía más**, le animamos a planificar cómo profundizar con el editor completo después de abrir su juego con el botón [GUARDAR EN MIS PROYECTOS]. 

- ¿Qué otras teselas podrías añadir a la cueva?
- ¿Podría perseguirte algo mientras conduces por la cueva?
- ¿Cómo puedes hacer que tu camión vaya más rápido o más despacio con los botones de flecha?

##### ¿Y ahora qué?

Cuando el alumnado termine **Carrera de monster trucks**, puede seguir desarrollando sus habilidades con otro mapa de habilidades.

- [Prueba el mapa de habilidades «Salto en la jungla»](/skillmap/jungle)
- [Prueba el mapa de habilidades «Salva la galaxia»](/skillmap/galaxy)
- [Prueba nuestro tutorial «El tiempo vuela»](/tutorials/froggy)
