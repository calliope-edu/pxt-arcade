# Un montón de palos
### @explicitHints true


## {Introducción @showdialog}

Tu código de la actividad anterior ya está en el espacio de trabajo.

Vamos a añadir código para que se pueda ganar o perder.


![El tiempo corre](/static/skillmap/sparks/sparks2.gif "Vamos a añadir condiciones para ganar y perder." )




## {2. Juega a tu juego}


**¡Juega al juego de clics!**

¡Pulsa el botón (A) o la **barra espaciadora** y mira cómo sube el puntaje!




~hint Mi juego no funciona ⚠️

---

Si tu código no funciona y no descubres por qué, haz clic en
<br/>"Reemplazar mi código"<br/>
Así los bloques de tu espacio de trabajo se sustituirán por un nuevo código inicial.

hint~





## {3. Ganar}

**Añade un evento de puntaje.**

- :id card: Desde la categoría ``||info:Información||``, arrastra<br/>
``||info:en puntaje [30]||``<br/>
a un **espacio libre** del espacio de trabajo.



#### ~ tutorialhint

```blocks
info.onScore(30, function () {})
```



## {4. Fin del juego}

**Gana el juego cuando el puntaje llegue a 30.**

- :circle: Desde la categoría ``||game:Juego||``, arrastra<br/>
``||game:fin del juego <GANAR>||``<br/>
dentro del contenedor **vacío** <br/>
``||info(noclick):en puntaje [30]||``.



#### ~ tutorialhint

```blocks
info.onScore(30, function () {
    game.gameOver(true)
})
```






## {5. ¡Comprueba tu juego!}


- :binoculars: Prueba tu proyecto en la ventana del juego.

Pulsa el botón (A) lo más rápido que puedas. Cuando tu puntaje llegue a 30, deberías ganar el juego.




## {6. Cuenta los segundos}

Ahora mismo, el puntaje ganador siempre es 30. Vamos a cambiar el puntaje final por el tiempo que has tardado en ganar y luego celebraremos el puntaje "más bajo".

- :id card: Desde la categoría ``||info:Información||``, arrastra<br/>
``||info:fijar puntaje a [0]||``<br/>
**al principio** del contenedor<br/>
``||info(noclick):en puntaje [30]||`` que ya está en el espacio de trabajo.

- :circle: Desde la categoría ``||game:Juego||``, arrastra<br/>
``||game:tiempo desde el inicio (décimas)||``<br/>
y úsalo para sustituir el **0** del bloque <br/>
``||info(noclick):fijar puntaje a [0]||``.



#### ~ tutorialhint

```blocks
info.onScore(30, function () {
    //@highlight
    info.setScore(game.timeSinceStartSec())
    game.gameOver(true)
})
```




## {7. Gana el más bajo}


- :circle: Desde la categoría ``||game:Juego||``, arrastra<br/>
``||game:usar [puntuación más alta] como mejor puntuación||``<br/>
**al principio** del contenedor<br/>
``||info(noclick):en puntaje [30]||`` que ya está en el espacio de trabajo.

- :mouse pointer: Haz clic en ``||game:puntuación más alta||`` y elige
``||game: puntuación más baja||`` en el menú desplegable.



#### ~ tutorialhint

```blocks
info.onScore(30, function () {
    //@highlight
    game.setGameOverScoringType(game.ScoringType.LowScore)
    info.setScore(game.timeSinceStartSec())
    game.gameOver(true)
})
```




## {8. Perder}


**¡Hora de un desafío!** <br/>
❤️‍🔥 ❤️‍🔥 ❤️‍🔥

Es demasiado fácil llegar a 30 puntos. Vamos a restar un punto cada segundo para que sea más emocionante.


- :circle: Desde la categoría ``||game:Juego||``, arrastra<br/>
``||game: al actualizar el juego cada [500] ms||``<br/>
a **un espacio libre** del espacio de trabajo.

- :mouse pointer: Cambia **500** ms por **1000** ms (que es exactamente 1 segundo).



#### ~ tutorialhint

```blocks
game.onUpdateInterval(1000, function () { })
```


## {9. Perder}


- :id card: Desde la categoría ``||info:Información||``, arrastra<br/>
``||info: cambiar puntaje por [1]||``<br/>
dentro del contenedor **vacío**<br/>
``||game(noclick): al actualizar el juego cada [1000] ms||``<br/>
que ya está en el espacio de trabajo.

- :mouse pointer: Cambia **1** por **-1** para restar un punto.



#### ~ tutorialhint

```blocks
game.onUpdateInterval(1000, function () {
//@highlight
        info.changeScoreBy(-1)
})
```





## {10. ¡Comprueba tu juego!}


- :binoculars: Prueba tu proyecto en la ventana del juego.

Pulsa el botón (A) lo más rápido que puedas y mira si llegas a 30 puntos antes de que te resten demasiados.





## {11. Ya basta}

Vamos a añadir una forma de perder el juego cuando el puntaje baje demasiado por debajo de cero.

🕰️ 🕰️ 🕰️

- :id card: Desde la categoría ``||info:Información||``, arrastra<br/>
``||info:en puntaje [30]||``<br/>
a un **espacio libre** del espacio de trabajo.

- :mouse pointer: Haz clic en el contenedor vacío y cambia **30** por **-5**.


#### ~ tutorialhint

```blocks
info.onScore(-5, function () { })
```




## {12. Ya basta}



- :circle: Desde la categoría ``||game:Juego||``, arrastra<br/>
``||game:fin del juego <GANAR>||``<br/>
dentro del contenedor **vacío** <br/>
``||info(noclick):en puntaje [-5]||``.

- :mouse pointer: Haz clic en **`<GANAR`>** y cámbialo a **`<PERDER`>**.



#### ~ tutorialhint

```blocks
info.onScore(-5, function () {
    //@highlight
    game.gameOver(false)
})
```






## {13. ¡Comprueba tu juego!}


- :binoculars: Mira la ventana del juego.

No pulses ningún botón ni tecla... al cabo de cinco segundos deberías perder el juego.



## {14. Juega otra vez}


- :binoculars: ¡Reinicia tu juego y vuelve a jugar!

Pulsa el botón (A) lo más rápido que puedas. ¿Ahora es más difícil ganar?




## {9. Final}

**👨🏽‍🚒 ¡Estás QUE ARDES! 👨🏽‍🚒**

¡Qué juego tan genial tienes!


~hint ¿Cómo comparto mi juego?💡

---

**¿Quieres compartir tu juego?**

Haz clic en "Listo" para volver al mapa de habilidades. Abajo a la derecha encontrarás el botón de compartir.

![Comparte tu tarjeta](/static/skillmap/sparks/share.gif )

hint~


Cuando estés listo, haz clic en **Listo** para volver al mapa de habilidades y recoger tu recompensa.

<!--so you can
add levels to your game! -->


```blockconfig.global
info.onScore(30, function () {})
game.gameOver(true)
let kindling = sprites.create(img`.`, SpriteKind.Player)
kindling.setPosition(70, 80)
kindling.startEffect(effects.fire)

info.onScore(30, function () { })
```

```template

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
        info.changeScoreBy(1)
        kindling.startEffect(effects.fire, 500)
})

let kindling: Sprite = null
scene.setBackgroundImage(sparks.background)
kindling = sprites.create(sparks.pile1, SpriteKind.Player)
kindling.setPosition(70, 80)
```

```ghost
info.onScore(30, function () {
    game.gameOver(true)
})

game.onUpdateInterval(1000, function () {
    if (inCutscene == false) {
        info.changeScoreBy(currentLevel * -1)
    }
})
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
