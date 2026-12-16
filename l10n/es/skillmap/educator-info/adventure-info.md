# Programa una aventura

**Una página para docentes y familias**

El mapa de habilidades **Programa una aventura** introduce conceptos sencillos de diseño de juegos y de informática a través de un divertido juego de aventuras de texto con estilo retro.

En estas actividades, el alumnado crea una aventura de texto con MakeCode Arcade. Este mapa de habilidades está pensado para estudiantes que son nuevos en MakeCode y tienen poca o ninguna experiencia programando.

La propuesta está diseñada para alumnado de entre 12 y 16 años e incluye un total de 3 tutoriales (unos 75 minutos de clase). Al final del itinerario de aprendizaje, el alumnado recibe un certificado de finalización y una insignia.

|                 | Minutos* |  Conceptos clave |
| --------------- | -------- |  ------------ |
| Empieza tu viaje    |20  |  Condicionales, eventos |
| Hazlo espectacular   |25 |  Música, imágenes, funciones |
| Vidas y oro   |30  |  Funciones, contar historias |

\* Los minutos son estimaciones y se refieren al tiempo necesario para seguir las instrucciones. Recomendamos reservar tiempo adicional para la creatividad y la depuración.


### Objetivos de aprendizaje

Al terminar «Programa una aventura», el alumnado habrá conocido todos los elementos que necesita para crear con éxito su propio juego de aventuras de texto con MakeCode Arcade, entre ellos:

#### Conceptos de informática

- Secuencias y algoritmos
- Eventos
- Entradas del usuario
- Condicionales
- Funciones


#### Conceptos de diseño de juegos

- Criterios para ganar o perder
- Música y efectos de sonido
- Diseño de imágenes
- Diseño de historias



#### 1. Empieza tu viaje

| Actividad | Empieza tu viaje (20 min) |
|---|---|
| ![Vista previa de Empieza tu viaje](/static/skillmap/adventure/adventure1.gif) | ¡Crea una historia de aventuras con condicionales! |
| Bloques usados |  ``[adventure.addToTextlog(" ")]`` <br/> ``[pauseUntil(() => controller.anyButton.isPressed())]``  <br/> ``[if (controller.A.isPressed()) {}else{}]`` <br/> ``[game.gameOver(true)]``|
| Solución de ejemplo | [Proyecto Empieza tu viaje](https://makecode.com/_iEp94zKPD4VX) |

#### 2. Hazlo espectacular

| Actividad | Hazlo espectacular (25 min) |
|---|---|
| ![Vista previa de Hazlo espectacular](/static/skillmap/adventure/adventure2.gif) | ¡Crea tu propia música e imágenes para mejorar tu aventura!|
| Bloques usados | ``[function quest1() {} quest1()]`` <br/> ``[music.play( (music.createSong(hex`00780004080200`)), music.PlaybackMode.InBackground)]`` <br/> ``[ adventure.addImageToTextLog()]`` |
| Solución de ejemplo | [Proyecto Hazlo espectacular](https://makecode.com/_LW6JyKFvJMuA) |

#### 3. Vidas y oro

| Actividad | Vidas y oro (30 min) |
|---|---|
| ![Vista previa de Vidas y oro](/static/skillmap/adventure/adventure3.gif) | ¡Completa tu juego con funciones añadiendo más misiones, con peligros y recompensas! |
| Bloques usados | ``[info.setLife(5)]`` <br/> ``[info.changeLifeBy(-1)]`` <br/>``[adventure.changeScoreOverride(adventure.Currency.Coins, 5)]`` |
| Solución de ejemplo | [Proyecto Vidas y oro](https://arcade.makecode.com/S86685-42080-20608-87423) |



##### Ideas para ampliar el juego

Cuando el alumnado haya terminado «Programa una aventura», puede volver al mapa de habilidades y hacer clic en «GUARDAR EN MIS PROYECTOS». Así el juego se abre en una ventana con la caja de herramientas completa. Aquí tienes algunas ampliaciones que pueden probar:

- Añadir efectos de sonido que suenen cuando quien juega tome una decisión buena o mala
- Dar más opciones a la historia usando los botones arriba, abajo, izquierda y derecha en lugar de A y B


### ¿Y ahora qué?

Al terminar «Programa una aventura», el alumnado puede continuar con estas actividades:

* [Globos que explotan](https://arcade.makecode.com/--skillmap#docs:/skillmap/balloon)
* [¡Día del pavo!](https://arcade.makecode.com/--skillmap#docs:/skillmap/turkey)


```package
adventure=github:microsoft/arcade-tutorial-extensions/adventure#v0.0.10
```
