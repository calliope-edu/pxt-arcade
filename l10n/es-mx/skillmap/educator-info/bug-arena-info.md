# Arena de bichos: logros de aprendizaje

**Una página para docentes y familias**

El mapa de habilidades **[Arena de bichos](https://aka.ms/ba)** introduce al alumnado en la inteligencia artificial (IA) con un enfoque de aprendizaje divertido, iterativo y basado en el juego.

En estas actividades, el alumnado programa su propio bicho con IA usando distintos algoritmos. Después compite contra otros bichos con IA para cubrir la pantalla de pintura.

Este mapa de habilidades está diseñado para alumnado de entre 8 y 15 años y dura unos 45 minutos (incluido el tiempo de juego). No hacen falta conocimientos previos de programación, y el alumnado no tiene contacto con ningún chatbot de IA.

Hay 3 itinerarios de aprendizaje para elegir. Al final del itinerario, el alumnado recibe un certificado de finalización y una insignia.

|  Tutorial                 | Duración   |  Dificultad |  Descripción |
| ------------------------- | ---------- | ----------- | ------------ |
| Algoritmo aleatorio          | 8 minutos  | fácil        | El alumnado programa un algoritmo aleatorio para su bicho.  ([Solución](https://makecode.com/_YHA76faXLVgx)) |
| Algoritmo del cuadrado         | 10 minutos | medio      | El alumnado programa un algoritmo con el que su bicho se mueve en cuadrados concéntricos.  ([Solución]( https://makecode.com/_HFrcvoUYaMg7)) |
| Algoritmo de ida y vuelta  | 11 minutos | difícil        | El alumnado programa un algoritmo con el que su bicho va y viene por la pantalla.  ([Solución]( https://makecode.com/_aipRXiJfsX6T)) |
| Batalla en la torre              | 2 minutos  | jugar   | El alumnado enfrenta en la torre sus propios algoritmos de IA a otros bichos con IA. |

Nota: La duración es una estimación y se refiere al tiempo necesario para seguir las instrucciones. ¡Recomendamos reservar tiempo adicional para la creatividad, la depuración y el juego!

## Desarrollo de la alfabetización en IA

El mapa de habilidades Arena de bichos enseña IA en el sentido _clásico_. Los primeros sistemas de IA eran algoritmos que aprendían a resolver problemas, como recorrer laberintos o competir en juegos sencillos. Eso es justo lo que hace el alumnado en la Arena de bichos: diseña estrategias y las mejora poco a poco observando y experimentando.
 
Como videojuego, la Arena de bichos no usa IA generativa ni aprendizaje automático; se centra en la [IA de videojuegos](https://es.wikipedia.org/wiki/Inteligencia_artificial_en_videojuegos), que simula decisiones estratégicas de personajes controlados por la computadora.

El objetivo de aprendizaje de la Arena de bichos es desarrollar la alfabetización en IA. Por eso el alumnado tiene que analizar cómo se comporta el algoritmo de su rival, deducir cómo "piensa" y adaptar su propia estrategia en consecuencia. Son las mismas habilidades críticas que se usan hoy para evaluar sistemas de IA reales: entender su comportamiento, detectar sesgos y comprender cómo toman decisiones los modelos.

Algunos ejemplos históricos aportan contexto sobre estos sistemas y estrategias de IA clásicos:

| Sistema de IA temprano | Habilidad en la Arena de bichos | Primer sistema de IA (enlace) |
|-|-|-|
| Ratones que resuelven laberintos	| Estrategia de recorrido	| [Theseus (1950–1951)](https://historyof.ai/shannon) |
| IA de damas | Predecir al rival	| [Programa de damas de Arthur Samuel (1952)](https://en.wikipedia.org/wiki/Arthur_Samuel_%28computer_scientist%29) y [Deep Blue de IBM (1995)](https://en.wikipedia.org/wiki/Deep_Blue_(chess_computer)) |
|Algoritmos de búsqueda | Elegir el mejor movimiento | [Búsqueda en profundidad/anchura (años 50)](https://en.wikipedia.org/wiki/Breadth-first_search) |
| Robot Shakey | Planificar antes de actuar | [Shakey the Robot (1966–1972)](https://en.wikipedia.org/wiki/Shakey_the_robot) |

## Objetivos de aprendizaje

Esta actividad se basa en el [AI Literacy Framework](https://ailiteracyframework.org). Este marco capacita al alumnado para relacionarse con la IA y crear con ella de forma positiva y significativa, ampliar sus habilidades técnicas y su comprensión, y desenvolverse con éxito en un mundo marcado por la IA.

Esta actividad cubre las siguientes competencias de alfabetización en IA:

**Interactuar con la IA**
- Valorar si los resultados de la IA deben aceptarse, revisarse o descartarse
- Investigar cómo los sistemas de IA predictiva pueden ampliar y limitar las perspectivas

**Crear con la IA**
- Usar sistemas de IA para explorar nuevas perspectivas y enfoques a partir de ideas propias
- Colaborar con sistemas de IA para obtener comentarios, perfeccionar resultados y reflexionar sobre los procesos de pensamiento
- Explicar con un lenguaje preciso, que evite humanizarlos, cómo realizan las tareas los sistemas de IA

**Diseñar la IA**
- Describir cómo se pueden diseñar sistemas de IA para apoyar la solución de un problema de la comunidad
- Evaluar sistemas de IA según criterios establecidos, resultados esperados y comentarios de los usuarios
- Describir la finalidad, el público destinatario y los límites de un modelo de IA

## Materiales didácticos

Para esta unidad didáctica están disponibles los siguientes materiales:
- Guía para docentes
- Presentación de PowerPoint con preguntas para el debate
- Ficha de trabajo para el alumnado para imprimir
- Solución de ejemplo de la ficha de trabajo
- Certificado para imprimir

Encontrarás todos los materiales en: [https://aka.ms/bug-arena-educator](https://aka.ms/bug-arena-educator) 

## Explicación de los bloques

### Al iniciar

![Al iniciar](/static/skillmap/bug-arena/onstart.png "on start")

El código del bloque **al iniciar** se ejecuta en cuanto empieza el programa.

### Cada

![Cada](/static/skillmap/bug-arena/every.png "every")

El código del bloque **cada** se ejecuta a intervalos fijos de tiempo, en milisegundos (ms).

### Al chocar con la pared

![Al chocar con la pared](/static/skillmap/bug-arena/onbumpwall.png "on bump wall")

El código del bloque **al chocar con la pared** se ejecuta cuando el bicho choca con una pared.

### Girar

![Girar](/static/skillmap/bug-arena/turn.png "turn")

Gira el bicho un número determinado de grados a partir de su dirección actual. Un número positivo gira en el sentido de las agujas del reloj; un número negativo, en sentido contrario.

![Ángulo de giro](/static/skillmap/bug-arena/turn-angle.png "turn angle")

### Orientar hacia

![Orientar hacia](/static/skillmap/bug-arena/facetowards.png "face towards")

Orienta el bicho hacia un ángulo concreto en grados, donde: 0 = derecha, 90 = abajo, 180 = izquierda, 270 = arriba

![Orientación en grados](/static/skillmap/bug-arena/degrees.png "face towards degrees")

### Ejecutar después de

![Ejecutar después de](/static/skillmap/bug-arena/runafter.png "run after")

Espera un tiempo determinado en milisegundos (ms) antes de ejecutar el código que contiene.

### Distancia al color

![Distancia al color](/static/skillmap/bug-arena/distancetocolor.png "distance to color")

Devuelve la distancia en píxeles desde la parte delantera del bicho hasta su propio color.

### Elegir al azar

![Elegir al azar](/static/skillmap/bug-arena/pickrandom.png "pick random")

Devuelve un número entero aleatorio entre un valor mínimo y uno máximo.

## ¿Y ahora qué?

Cuando el alumnado haya terminado la **Arena de bichos**, anímalo a trabajar con otro mapa de habilidades.

- [Prueba el mapa de habilidades Mono de la jungla](@homeurl@--skillmap#docs:/skillmap/jungle)
- [Prueba el mapa de habilidades Salva la galaxia](@homeurl@--skillmap#docs:/skillmap/galaxy)
- [Prueba nuestro tutorial El tiempo vuela](@homeurl@#tutorial:/tutorials/froggy)
