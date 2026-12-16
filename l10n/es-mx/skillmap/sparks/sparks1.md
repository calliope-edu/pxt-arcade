# Un montón de palos
### @explicitHints true


## prehistórico (adjetivo) @showdialog


_pre-his-tó-ri-co_

: de una época anterior a que las personas dejaran registros escritos

---

Este tutorial te ayudará a crear tu propio juego, ambientado cerca del prehistórico monte Carmelo, en Israel. Tu objetivo es encender un fuego antes de que el viento se lleve tus chispas.

![Chispas de hoguera](/static/skillmap/sparks/sparks1.gif "Vamos a crear chispas")




## {2. Tu primer bloque}

**¿Listo para empezar a programar?**

Vamos a crear como escenario una cueva cerca de las montañas.


- :tree: Ve a la categoría ``||scene: Escenario||`` **en la caja de herramientas** y toma <br/>
``||scene:establecer imagen de fondo a [ ]||``<br/>
Luego arrástralo dentro del bloque vacío <br/>
``||loops(noclick): al inicio||`` <br/>
que ya está en el espacio de trabajo.



~hint ¿Qué significa eso? 🤷🏽

---

En las instrucciones resaltamos algunos textos para ayudarte a saber qué tienes que buscar.

Por ejemplo, cuando te sugerimos el bloque <br/>
``||scene:establecer imagen de fondo a [ ]||``<br/>
nos referimos a este: <br/>

```block
scene.setBackgroundImage(img`.`)
```

hint~


#### ~ tutorialhint

```blocks
scene.setBackgroundImage(img`.`)
```


## {3. Elige la cueva}

**Elige un fondo de cueva.**

- :paint brush: Haz clic en el recuadro vacío y cambia a la **Galería**
![Cambiar a la Galería](/static/skillmap/assets/gallery.png "cambiar a la ventana de la Galería")
<br/>Elige uno de los fondos de cueva.<br/>
![Elige el fondo que parece un fondo lleno de agujeros.](/static/skillmap/sparks/cave.png "Elige una cueva de Mis recursos.")
<br/>Luego haz clic en **Listo**.





#### ~ tutorialhint

```blocks
scene.setBackgroundImage(sparks.background)
```



## {4. ¡Comprueba tu juego!}


- :binoculars: ¡Mira tu proyecto en la ventana del juego y fíjate en lo que ha cambiado!

Deberías ver un fondo de cueva con una hoguera vacía en el centro.


![La ventana del juego está abajo a la derecha](/static/skillmap/sparks/game.png "Haz clic en la ventana pequeña del juego para abrir la ventana grande.")








## {5. Añade el objeto}


Vamos a añadir a nuestro juego un **OBJETO** que parezca leña para encender el fuego.

~hint ¿Qué es un objeto (sprite)? 💡

---

En Arcade, cada personaje o imagen que hace algo se llama **OBJETO** (en inglés, *sprite*).

Los objetos tienen propiedades que puedes usar y cambiar: por ejemplo, la escala, la posición y el tiempo de vida.

Nuestra leña también será un objeto.

hint~

<br/>

- :paper plane: Desde la categoría ``||sprites: Objetos||`` **de la caja de herramientas**, toma <br/>
``||variables(sprites):fijar [kindling] a objeto [ ] de tipo [Jugador]||``<br/>
y encájalo **al final** del bloque ``||loops(noclick): al inicio||`` que ya está en el espacio de trabajo.


#### ~ tutorialhint

```blocks
scene.setBackgroundImage(sparks.background)
//@highlight
let kindling = sprites.create(img`.`, SpriteKind.Player)
```



## {6. Elige la leña}


- :mouse pointer: Haz clic en el cuadrado vacío del nuevo bloque y cambia a la
**Galería**.

![Cambiar a la Galería](/static/skillmap/assets/gallery.png "cambiar a la ventana de la Galería")

- :mouse pointer: Elige **pile1** (es el montón de palos más grande de la galería) y haz clic en **Listo**.



#### ~ tutorialhint

```blocks
scene.setBackgroundImage(sparks.background)
//@highlight
let kindling = sprites.create(sparks.pile1, SpriteKind.Player)
```




## {7. ¡Comprueba tu juego!}


- :binoculars: ¡Mira tu proyecto en la ventana del juego!

Deberías ver un montón de leña flotando sobre el suelo.




## {8. Coloca la leña}

Vamos a alinear la **leña** con la hoguera de piedra.

- :paper plane: Desde la categoría ``||sprites:Objetos||``, toma <br/>
``||sprites:establecer [kindling] en la posición x [70] y [80]||`` <br/>
y encájalo **al final** del bloque ``||loops(noclick): al inicio||`` que ya está en el espacio de trabajo.


#### ~ tutorialhint

```blocks
scene.setBackgroundImage(sparks.background)
let kindling = sprites.create(sparks.pile1, SpriteKind.Player)
//@highlight
kindling.setPosition(70, 80)
```




## {9. Haz chispas}

🔥 **Crea chispas** 🔥

- :game: Desde la categoría ``||controller: Controles||`` **de la caja de herramientas**, toma <br/>
``||controller: cuando botón [A] [presionado]||`` <br/>
y déjalo en un espacio libre del espacio de trabajo.


Este es un bloque de **EVENTO**. Hace que la **ACCIÓN** que contiene se ejecute cada vez que se pulsa el botón (A).

~hint ¡Cuéntame más sobre los eventos! 💡

---

Los eventos son cosas que pueden pasar (o no) mientras se ejecuta el código. Un jugador puede pulsar un botón, un temporizador puede acabarse o un objeto puede superponerse con otro.

En Arcade puedes asignar una acción especial a cada uno de estos eventos.

hint~


#### ~ tutorialhint

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () { })
```



## {10. Añade puntos}

Ahora podemos sumar un punto cada vez que se pulse el botón (A).

Esa es la **ACCIÓN** que va con nuestro **EVENTO**.


- :id card: Desde la categoría ``||info: Información||`` de la caja de herramientas, toma <br/>
``||info: cambiar puntaje por [1]||`` <br/>
y arrástralo dentro del bloque vacío <br/>
``||controller(noclick): cuando botón [A] [presionado]||`` <br/>
que ya está en el espacio de trabajo.



#### ~ tutorialhint
```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    //@highlight
    info.changeScoreBy(1)
})
```




## {11. Añade fuego}

Por último, vamos a añadir un efecto de chispas con cada clic.


- :paper plane: Desde la categoría ``||sprites: Objetos||`` de la caja de herramientas, toma <br/>
``||sprites: [kindling] empieza [fuego] efecto||`` <br/>
y arrástralo a cualquier sitio dentro del bloque <br/>
``||controller(noclick): cuando botón [A] [presionado]||`` <br/>
que ya está en el espacio de trabajo.


#### ~ tutorialhint
```blocks
let kindling: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(1)
    //@highlight
    kindling.startEffect(effects.fire)
})
```




## {12. ¡Comprueba tu juego!}


- :binoculars: ¡Mira tu proyecto en la ventana del juego!

Cada vez que pulses el botón (A), las chispas deberían prender tu leña. Además, deberías conseguir un punto con cada clic.




## {13. Un poco más suave}

Ahora mismo las chispas salen demasiado rápido. Vamos a cambiarlo.

- :mouse pointer: Haz clic en el signo más blanco a la derecha del bloque <br/>
``||sprites: [kindling] empieza [fuego] efecto||``.


#### ~ tutorialhint
```blocks
let kindling: Sprite = null

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(1)
    //@highlight
        kindling.startEffect(effects.fire, 500)
})
```




## {14. ¡Juega!}

- :binoculars: ¡Mira lo que has creado!

¿Cuántos puntos consigues en veinte segundos?




## {15. Final}

**🪵 ¡Buen trabajo! 🪵**

Has creado un juego de clics.


~hint ¿Cómo comparto mi juego?💡

---

**¿Quieres compartir tu juego?**

Haz clic en "Listo" para volver al mapa de habilidades. Abajo a la derecha encontrarás el botón de compartir.

![Comparte tu tarjeta](/static/skillmap/sparks/share.gif )

hint~


Cuando estés listo, haz clic en **Listo** para volver al mapa de habilidades, ¡donde podrás añadir una forma de ganar o perder!


```blockconfig.global
info.onScore(30, function () {})
game.gameOver(true)
let kindling = sprites.create(img`.`, SpriteKind.Player)
kindling.setPosition(70, 80)
kindling.startEffect(effects.fire)

```


```ghost

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
        info.changeScoreBy(1)
        kindling.startEffect(effects.fire, 500)
})
info.onScore(30, function () {
    game.gameOver(true)
})
let kindling: Sprite = null
scene.setBackgroundImage(sparks.background)
kindling = sprites.create(sparks.pile1, SpriteKind.Player)
kindling.setPosition(70, 80)
```




```package
arcade-carnival=github:microsoft/arcade-carnival
arcade-storytelling=github:microsoft/arcade-storytelling
arcade-text=github:microsoft/arcade-text
sparks=github:kiki-lee/sparks#v0.0.4
```



```customts
namespace game {
    /**
     * This is a reporter block that returns
     * the number of seconds since the game started
     */
    //% block="tiempo desde el inicio (décimas) "
    export function timeSinceStartSec(): number {
        return game.runtime()/100;
    }
}
```
