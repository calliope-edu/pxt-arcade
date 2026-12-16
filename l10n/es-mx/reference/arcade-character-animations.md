# arcade-character-animations

Una extensión de MakeCode Arcade para crear reglas que controlan cuándo se ejecutan animaciones en un objeto.

## Reglas básicas

Para añadir animaciones a un objeto, primero tienes que crear una "regla" que indique cuándo se ejecuta la animación. Las reglas tienen varias partes, y cada una describe un comportamiento del objeto. Por ejemplo, si hacemos un juego de plataformas, podríamos usar estas reglas para las animaciones de correr:

* Correr a la derecha: "Moving" + "Facing Right" + "Is Hitting Wall Down"
* Correr a la izquierda: "Moving" + "Facing Left" + "Is Hitting Wall Down"

En este ejemplo, "Is Hitting Wall Down" comprueba si el objeto está en el suelo o no.

Si nuestro objeto también tiene que saltar, podríamos crear otras dos reglas como estas:

* Saltar a la derecha: "Moving" + "Facing Right"
* Saltar a la izquierda: "Moving" + "Facing Left"

Quizá te des cuenta de que una de las reglas de salto se cumple siempre que se cumplen las reglas de correr. En esta extensión, la regla más específica siempre tiene prioridad sobre las demás. Así que, si un objeto se mueve, mira a la derecha y toca una pared por abajo, se ejecuta la regla de correr, porque es más específica (tiene tres partes en lugar de dos).

### Ejemplo: caminar en cuatro direcciones

Este ejemplo muestra cómo crear un juego sencillo con vista desde arriba en el que puedes caminar en las cuatro direcciones.

https://makecode.com/_XV2EmJas4i8o

![Una imagen de los bloques del ejemplo con vista desde arriba](/static/libs/arcade-character-animations/image1.png)

¡Podrías ampliar este ejemplo añadiendo animaciones para cuando el personaje empuja una pared!

### Ejemplo: juego de plataformas con desplazamiento lateral

Este ejemplo crea animaciones típicas que podrías usar en un juego de plataformas: correr, saltar y estar quieto.

https://makecode.com/_AD7hpC9pzW47

![Una imagen de los bloques del ejemplo de plataformas](/static/libs/arcade-character-animations/image2.png)

¡Podrías ampliar este ejemplo añadiendo animaciones distintas para saltar y para caer!

Fuente: [microsoft/arcade-character-animations](https://github.com/microsoft/arcade-character-animations/tree/v0.1.0) (v0.1.0)

```package
arcade-character-animations
```
