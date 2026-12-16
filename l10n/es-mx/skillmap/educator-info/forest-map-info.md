# Sobre el mapa de habilidades "Salva el bosque"

**Una página para docentes y familias**

El mapa de habilidades **Salva el bosque** usa bloques de código sencillos y extensiones de MakeCode Arcade para poner en práctica conceptos básicos de juegos.

En estas actividades cortas, el alumnado programa un juego que reproduce las condiciones de un incendio forestal y, después, ¡un avión apagafuegos que rocía agua y apaga las llamas! Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

La propuesta está diseñada para alumnado de entre 11 y 18 años e incluye un total de 6 tutoriales (unos 54 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización.

|                 | Minutos* | Conceptos clave |
| --------------- | -------- | ------------ |
| Prepara tu avión | 7  | Movimiento, sprites |
| Al rojo vivo | 8  | Eventos, bucles, azar |
| Extinción de incendios | 10 | Eventos, proyectiles |
| Se extiende como la pólvora | 10 | Eventos, variables, colisiones |
| Todo a la vista | 9 | Indicadores, personalización |
| ¡Sigue adelante! | 10 | Animaciones, sonidos |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. No incluyen el tiempo para diseñar recursos ni para volver a familiarizarse con código ya escrito. Recomendamos reservar tiempo adicional para la creatividad y la depuración.

### Objetivos de aprendizaje

Al terminar el mapa de habilidades **Salva el bosque**, el alumnado habrá conocido elementos de informática y de diseño de juegos con MakeCode Arcade.

En concreto, trabaja los siguientes temas:

- Bucles
- Eventos
- Variables
- Mapas de teselas
- Movimiento
- Colisiones
- Proyectiles
- Animación
- Sonidos
- Mecánicas de fuerza/vida


### Proyectos

A lo largo de estos proyectos, el alumnado construye paso a paso un juego en el que su avión dispara agua a las llamas para debilitarlas hasta que por fin se apagan.


#### 1. Prepara tu avión
| Actividad | Prepara tu avión (7 min) |
|---|---|
| ![Vista previa de Prepara tu avión](/static/skillmap/forest/forest1.gif) | ¡Prepara tu avión para que pueda llegar a donde haga falta!  |
| Bloques usados | ``[tiles.setTilemap(tilemap`level1`)]``<br/>``[let miSprite = sprites.create(img`.`, SpriteKind.Player)]``<br/>``[let miSprite: Sprite=null; controller.moveSprite(miSprite)]``<br/>``[let miSprite: Sprite=null; scene.cameraFollowSprite(miSprite)]`` |
| Solución de ejemplo | [Proyecto Prepara tu avión](https://makecode.com/_epJ1pWYYeVyY) |

#### 2. Al rojo vivo
| Actividad | Al rojo vivo (8 min) |
|---|---|
| ![Vista previa de Al rojo vivo](/static/skillmap/forest/forest2.gif) | ¡Añade incendios aleatorios a tu mapa usando bucles!  |
| Bloques usados | ``[for (let index = 0; index < 4; index++) {}]``<br/>``[sprites.create_spreading_fire(img`transparency16`, assets.tile`transparency16`)]``<br/>``[sprites.on_fire_created()]``<br/>``[scene.createParticleEffectAtLocation(location, effects.fire)]`` |
| Solución de ejemplo | [Proyecto Al rojo vivo](https://makecode.com/_Uq6C8RKcg5g4) |

#### 3. Extinción de incendios
| Actividad | Extinción de incendios (10 min) |
|---|---|
| ![Vista previa de Extinción de incendios](/static/skillmap/forest/forest3.gif) | Equipa tu avión con una manguera de agua para mantener los incendios bajo control.  |
| Bloques usados | ``[controller.A.onEvent(ControllerButtonEvent.Repeated, function () {})]``<br/>``[let miSprite: Sprite=null; sprites.spray(miSprite, img`.`)]``<br/>``[sprites.set_flame_strength(location, 5)]``<br/>``[scene.onOverlapTile(SpriteKind.Water, assets.tile`transparency16`, function (sprite, location))]``<br/>``[let sprite: Sprite=null; sprite.destroy()]``<br/>``[sprites.change_flame_strength_by(sprite, -1)]``<br/>``[sprites.on_fire_destroyed(function (location))]``<br/>``[scene.clearParticleEffectsAtLocation(location)]``<br/>``[tiles.setTileAt(location, assets.tile`transparency16`)]`` |
| Solución de ejemplo | [Proyecto Extinción de incendios](https://makecode.com/_Vme4T0TkA1E3) |

#### 4. Se extiende como la pólvora
| Actividad | Se extiende como la pólvora (10 min) |
|---|---|
| ![Vista previa de Se extiende como la pólvora](/static/skillmap/forest/forest4.gif) | Las condiciones meteorológicas y ambientales, como la sequía, el viento, la densidad de la vegetación y la sequedad, pueden hacer que los incendios se extiendan más rápido. Vamos a simular esas condiciones en nuestro juego.  |
| Bloques usados | ``[game.set_health_of_trees(7)]``<br/>``[game.set_strength_of_wind(3)]``<br/>``[game.set_dryness_of_grass(3)]``<br/>``[game.onUpdate(function () {})]``<br/>``[sprites.random_spread()]``|
| Solución de ejemplo | [Proyecto Se extiende como la pólvora](https://makecode.com/_0MWamcehqV22) |

#### 5. Todo a la vista
| Actividad | Todo a la vista (9 min) |
|---|---|
| ![Todo a la vista](/static/skillmap/forest/forest5.gif) | La informática es más importante que nunca para la extinción de incendios. Vamos a añadir un visor frontal (HUD) para que quien pilota reciba en tiempo real información de la base de datos de incendios.  |
| Bloques usados | ``[hud.forest_hud(true)]``<br/>``[hud.danger_hud(true)]``<br/>``[hud.forest_hud(true)]`` |
| Solución de ejemplo | [Proyecto Todo a la vista](https://makecode.com/_b6Y46WUtkCeJ) |

#### 6. ¡Sigue adelante!
| Actividad | ¡Sigue adelante! (10 min) |
|---|---|
| ![Vista previa de ¡Sigue adelante!](/static/skillmap/forest/forest6.gif) | ¡Amplía tu juego! Experimenta con sonidos y animaciones para que tu juego sea realmente único.  |
| Bloques usados | ``[controller.left.onEvent(ControllerButtonEvent.Pressed, function () {})]``<br/>``[animation.runImageAnimation()]``<br/>``[music.thump.play()]`` |
| Solución de ejemplo | [Proyecto ¡Sigue adelante!](https://makecode.com/_Y9PK4P2iF6D0) |

##### Ideas para ampliar el juego

Mientras el alumnado trabaja en **¡Sigue adelante!**, le recomendamos planificar cómo profundizar más abriendo su juego en el editor completo con el botón [GUARDAR EN MIS PROYECTOS].

- ¿Qué otro entorno podría explorar mi avión? ¿Zonas residenciales? ¿El desierto?
- ¿Qué podría aparecer al azar en lugar de incendios? ¿Peces? ¿Ratones? ¿Muñecos de nieve?
- ¿Qué se podría mover en lugar de un avión? ¿Un barco? ¿Una lupa?

##### ¿Y ahora qué?

Cuando el alumnado termine **Salva el bosque**, puedes llevarlo a otro mapa de habilidades para que siga desarrollando sus habilidades.

- [Probar el mapa de habilidades "Arcade para principiantes"](/skillmap/beginner)
- [Probar el mapa de habilidades "Salto en la jungla"](/skillmap/jungle)
- [Probar el mapa de habilidades "Explorador espacial"](/skillmap/space)
- [Probar nuestro tutorial "El tiempo vuela"](/tutorials/froggy)


##### Más materiales para docentes

¿Quieres una programación de aula completa para esta actividad? Encontrarás más materiales en nuestra carpeta de SharePoint:

- [Materiales didácticos para docentes](https://1drv.ms/u/s!AqsgsTyHBmRBkjR0izvm6EQ2NqLp?e=YRsyz6)


```package
pxt-arcade-forest-fire=github:microsoft/arcade-forest-fire
```
