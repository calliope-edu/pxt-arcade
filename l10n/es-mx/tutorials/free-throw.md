# Tiro libre
### @explicitHints true

## {1. Introducción @showdialog}

¡Apunta bien y comprueba si consigues hacer un mate en este juego de tiros libres de baloncesto!

![Tiro libre de un jugador](/static/tutorials/free-throw/freethrow.gif)



## {2. Tu primer bloque}

**¿Listo para programar?**

Vamos a añadir una cancha de baloncesto como fondo.

---


- :tree: Ve **en la caja de herramientas** a la categoría ``||scene: Escenario||`` y toma <br/>
``||scene:establecer imagen de fondo a [ ]||``<br/>
y luego arrástralo al bloque vacío <br/>
``||loops(noclick): al inicio||`` <br/>
que ya está en el área de trabajo.



~hint ¿Qué significa esto? 🤷🏽

---

En los tutoriales resaltamos algunos textos para que sepas mejor qué tienes que buscar.

Por ejemplo, cuando te sugerimos el bloque <br/>
``||scene:establecer imagen de fondo a [ ]||``<br/>
nos referimos a este bloque <br/>

```block
scene.setBackgroundImage(img`.`)
```

que está en la categoría ``||scene:Escenario||`` de la caja de herramientas.

hint~

- :paint brush: Haz clic en el cuadrado gris vacío del bloque de fondo para dibujar una cancha de baloncesto <Br/>
(o cambia a la **Galería** para elegir la que hemos preparado).

<!--
<br/><br/>
💡 _The court image should be preloaded in the block, but you are welcome to edit the image if you like._
-->



#### ~ tutorialhint

```blocks
//@highlight
scene.setBackgroundImage(throw_imgs.court)
```




## {3. Mira la ventana de juego}


- :binoculars: ¡Mira tu proyecto en la ventana de juego!

Deberías ver el fondo de cancha de baloncesto que acabas de añadir.

![Busca la ventana de juego abajo a la derecha](/static/tutorials/free-throw/game.png)






## {4. Crea al deportista}

**¡Elige a tu jugadora o jugador!**<br/>
⛹🏾 ⛹🏼‍♀️ ⛹🏿‍♂️

---

- :paper plane: Arrastra desde ``||sprites:Objetos||`` el bloque<br/>
``||variables(sprites):fijar [athlete] a objeto [ ] de tipo [Jugador]||``<br/>
**al final** del contenedor
``||loops(noclick):al inicio||``.


~hint ¿Qué es un sprite? 💡

---

En Arcade, cada personaje o imagen que hace algo se llama **SPRITE**.

Los sprites tienen propiedades que puedes usar y cambiar, como el tamaño, la posición y la duración de vida.

Nuestra deportista o nuestro deportista también será un sprite.

hint~


- :paint brush: Haz clic en el cuadrado gris vacío del bloque de sprite para dibujar a tu personaje <Br/>
(o cambia a la **Galería** para elegir uno que hemos preparado).



<!-- 

<br/><br/>
💡 _The athlete image should be preloaded in the block, but you are welcome to edit the image if you like._
-->

#### ~ tutorialhint
```blocks
scene.setBackgroundImage(throw_imgs.court)
//@highlight
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)

```

## {5. Coloca al deportista abajo}


Vamos a mover al deportista hacia abajo para que tenga sitio.

---

- :paper plane: Toma de la categoría ``||sprites: Objetos||`` de la caja de herramientas <br/>
``||sprites: establecer [athlete] en la posición x [80] y [90]||`` <br/>
y arrástralo **al final** del bloque
``||loops(noclick): al inicio||``
que ya está en el área de trabajo.


~hint ¿Por qué 80 y 90? 💡

---

La pantalla mide 160 píxeles de ancho. Por eso, un valor **x** de **80** coloca al deportista en el centro, de izquierda a derecha.

El valor **y** de **90** coloca al deportista cerca del borde de abajo, porque la pantalla mide 120 píxeles de alto.

Estos números están elegidos para que el deportista quede en el sitio justo para los siguientes pasos... pero también puedes probar otros valores y ver qué pasa si los haces más grandes o más pequeños.

hint~




#### ~ tutorialhint
```blocks
scene.setBackgroundImage(throw_imgs.court)
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
//@highlight
athlete.setPosition(80, 90)
```





## {6. Pon la velocidad del deportista (movimiento)}

En este juego, tu deportista corre de un lado a otro.

---

- :paper plane:  Arrastra desde ``||sprites:Objetos||`` el bloque<br/>
``||sprites:ajustar la velocidad de [athelete] a vx [50] vy [0]||``<br/>
**al final** del contenedor <br/>
``||loops(onclick):al inicio||``.


~hint ¿Qué son vx y vy?💡

---

En MakeCode Arcade, **vx** significa "velocidad en dirección x", una forma complicada de decir "la velocidad de un lado a otro".

- Cuanto más grande sea tu valor de **vx**, más rápido se mueve algo hacia la derecha.
- Cuanto más pequeño sea tu valor de **vx**, más rápido se mueve hacia la izquierda.
- Si **vx** es 0, nada se mueve hacia los lados.


Del mismo modo, **vy** significa "velocidad en dirección y", una
forma complicada de decir "la velocidad de arriba abajo".

- Cuanto más grande sea tu valor de **vy**, más rápido se mueve algo hacia abajo.
- Cuanto más pequeño sea tu valor de **vy**, más rápido se mueve hacia arriba.
- Si **vy** es 0, nada se mueve hacia arriba ni hacia abajo.

hint~


#### ~ tutorialhint
```blocks
scene.setBackgroundImage(throw_imgs.court)
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
//@highlight
athlete.setVelocity(50, 0)
```



## {7. Vuelve a mirar la ventana de juego}


- :binoculars: ¡Mira tu proyecto en la ventana de juego!

Tu deportista debería echar a correr.




## {8. Haz que el deportista rebote en las paredes}

**¡El deportista se ha escapado!** <br/>
Vamos a añadir un bloque que lo mantenga en la cancha.

---

- :paper plane: Toma de ``||sprites:Objetos||`` un bloque <br/>
``||sprites:fijar [athlete] rebotar en la pared <activado>||`` <br/>
y arrástralo **al final** del contenedor <br/>
``||loops(noclick):al inicio||``. <br/>



#### ~ tutorialhint
```blocks
scene.setBackgroundImage(throw_imgs.court)
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
athlete.setVelocity(50, 0)
//@highlight
athlete.setBounceOnWall(true)

```




## {9. Crea la canasta}


Con lo que has aprendido al añadir al deportista, añade una canasta y colócala en el tablero.

---

~hint Recuérdamelo 🤨

- :paper plane: Arrastra desde ``||sprites:Objetos||`` el bloque<br/>
``||variables(sprites):fijar [hoop] a objeto [ ] de tipo [Goal]||``<br/>
**al final** del contenedor
``||loops(noclick):al inicio||`` y luego elige la canasta en la galería.

- :paper plane: Toma de la categoría ``||sprites: Objetos||`` de la caja de herramientas <br/>
``||sprites: establecer [hoop] en la posición x [80] y [35]||`` <br/>
y arrástralo **al final** del bloque
``||loops(noclick): al inicio||``
que ya está en el área de trabajo.

hint~


```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```


#### ~ tutorialhint
```blocks
scene.setBackgroundImage(throw_imgs.court)
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
athlete.setVelocity(50, 0)
athlete.setBounceOnWall(true)
//@highlight
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
//@highlight
hoop.setPosition(80, 35)
```



## {10. Lanza con el botón (A)}


Vamos a programar al deportista para que lance balones de baloncesto cuando se pulse el botón (A).


- :game: Arrastra desde ``||controller:Controles||`` el contenedor<br/>
``||controller:cuando botón [A] [presionado] ||``<br/>
a una zona **vacía** del área de trabajo.



```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```


#### ~ tutorialhint
```blocks
//@highlight
controller.A.onEvent(ControllerButtonEvent.Pressed, function () { })
```




## {11. Lanza los balones}

**Añade los proyectiles de balón de baloncesto.**


~hint ¿Qué son los proyectiles?💡

---

En MakeCode Arcade, los proyectiles son sprites que se mueven solos,
a menudo en gran cantidad.

Los proyectiles tienen propiedades extra que los sprites normales no tienen.
Por ejemplo, se destruyen solos en cuanto salen de la pantalla, para que
la computadora no se sobrecargue.

hint~

---


- :paper plane: Arrastra <br/>
``||variables(sprites):fijar [proyectil] a proyectil [ ] desde [athlete] con vx [0] vy [-100]||`` <br/>
al contenedor **vacío** <br/>
``||controller(noclick):cuando botón [A] [presionado] ||``.<br/>


- :paint brush: Haz clic en la imagen del balón en el bloque de proyectil si quieres dibujar tu propio balón.


<!--
💡 _The proyectil is a basketball, but you can click the ball and change it to whatever you like._
-->



```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```


#### ~ tutorialhint
```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proyectil = sprites.createProjectileFromSprite(throw_imgs.ball, athlete, 0, -100)
})
```




## {12. Pruébalo}


- :binoculars: ¡Mira tu juego!

Tu deportista debería moverse de un lado a otro de la cancha.

Cuando pulses el botón (A) (o la barra espaciadora), el deportista debería lanzar un balón hacia la parte de arriba de la pantalla.


💡 _En el siguiente paso añadiremos puntos._


~hint A mí no me funciona 🤷‍♂️

---

Compara tu código con los bloques de abajo para ver si falta algo:


```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proyectil = sprites.createProjectileFromSprite(throw_imgs.ball, athlete, 0, -100)
})


scene.setBackgroundImage(throw_imgs.court)
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
athlete.setVelocity(50, 0)
athlete.setBounceOnWall(true)
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```

hint~


```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```




## {13. Puntos por acertar}


**¡Ejecuta código cuando el balón toque la canasta!**

---


- :paper plane: Arrastra desde ``||sprites:Objetos||`` el contenedor<br/>
``||sprites:cuando [sprite] de tipo [Projectile] coincide con [othersprite] de tipo [Goal]||``<br/>
a una zona **vacía** del área de trabajo.


```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```


#### ~ tutorialhint
```blocks
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Goal, function (sprite, otroSprite) {

})
```



## {14. Puntos por canasta}

**Da un punto y destruye el balón.**

---


- :id card: Toma de ``||info:Información||`` <br/>
``||info:cambiar puntaje por [1]||``  <br/>
y arrástralo al contenedor **vacío** <br/>
``||sprites(noclick):cuando [sprite] de tipo [Projectile] coincide con...||``<br/>
que ya está en el área de trabajo.


- :paper plane: Toma de ``||sprites:Objetos||`` <br/>
``||sprites:destruir [sprite]||`` <br/>
y arrástralo **al final** del contenedor <br/>
``||sprites(noclick):cuando [sprite] de tipo [Projectile] coincide con...||``<br/>
del área de trabajo.


~hint ¿Por qué destruir "sprite"? 💡

---

Puede que pienses que deberíamos destruir **proyectil** o incluso **ball** para
quitar el balón que ha tocado la canasta. Pero en este contenedor de superposición tienes que
elegir <br/>
``||variables:sprite||`` o ``||variables:otroSprite||``<br/>
si te refieres a uno de los objetos **exactos** que se han tocado.

hint~



```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```


#### ~ tutorialhint
```blocks
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Goal, function (sprite, otroSprite) {
    info.changeScoreBy(1)
    sprites.destroy(sprite)
})
```



## {15. Vuelve a mirar la ventana de juego}


- :binoculars: ¡Mira tu proyecto en la ventana de juego!

¡Deberías conseguir exactamente un punto cada vez que tu balón toque la canasta!



```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```


## {16. Añade un límite de tiempo}

**¿Se te hace largo el juego?**<br/>
🕔 🕔 🕔

Todavía no hay forma de ganar.
Vamos a añadir una cuenta regresiva.

---

- :id card:  Toma de ``||info:Información||``<br/>
 ``||info:iniciar cuenta atrás [30] (s)||``<br/>
y arrástralo **al final** del contenedor <br/>
``||loops(noclick):al inicio||``.

---

🎮 **¡Juega a tu juego y mira cuántos puntos consigues en 30 segundos!**



```blockconfig.local
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
```


#### ~ tutorialhint
```blocks
scene.setBackgroundImage(throw_imgs.court)
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
athlete.setVelocity(50, 0)
athlete.setBounceOnWall(true)
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
info.startCountdown(30)
```


<!--## You did a great job!!! @showdialog


### What did you think of this tutorial?

### 😍  😑  ☹️

Would you like to tell us more?

(Yes)  (No)

-->



## {18. Final}

**🏀 ¡Bien hecho! 🏀**

---

¡Has programado un juego genial!

**¿Consigues 20 puntos antes de que la cuenta regresiva llegue a cero?**

Cuando termines de jugar, haz clic en **Listo** para compartir tu juego con tu familia y tus amigos.











#### ~ tutorialhint
```blocks
scene.setBackgroundImage(throw_imgs.court)
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
athlete.setVelocity(50, 0)
athlete.setBounceOnWall(true)
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
//@highlight
info.startCountdown(30)

```


```blockconfig.global
namespace SpriteKind {
    export const Goal = SpriteKind.create()
}
let athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
athlete.setVelocity(50, 0)

athlete.setBounceOnWall(true)
info.startCountdown(30)
sprites.destroy(sprite)

sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Goal, function (sprite, otroSprite) { })
proyectil = sprites.createProjectileFromSprite(throw_imgs.ball, athlete, 0, -100)
music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.InBackground)

scene.setBackgroundImage(img`.`)
```


```package
throw_imgs=github:kiki-lee/throw_imgs
```

```customts
namespace SpriteKind {
    //% isKind
    export const Goal = SpriteKind.create()
}

info.onCountdownEnd(function () {
    game.gameOver(true)
})
```


```ghost

    music.play(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proyectil = sprites.createProjectileFromSprite(assets.image`ball`, athlete, 0, -100)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Goal, function (sprite, otroSprite) {
    info.changeScoreBy(1)
    sprites.destroy(sprite)
})
let proyectil: Sprite = null
let athlete: Sprite = null
scene.setBackgroundImage(throw_imgs.court)
athlete = sprites.create(throw_imgs.dunk, SpriteKind.Player)
athlete.setPosition(80, 90)
athlete.setVelocity(50, 0)
athlete.setBounceOnWall(true)
let hoop = sprites.create(throw_imgs.hoop, SpriteKind.Goal)
hoop.setPosition(80, 35)
info.startCountdown(30)
info.onCountdownEnd(function () {
    game.gameOver(true)
})

game.setGameOverEffect(true, effects.confetti)
game.setGameOverMessage(true, "GAME OVER!")
game.setGameOverScoringType(game.ScoringType.HighScore)
```


```simtheme
{
    "palette": [
       "#000000",
        "#FFFFFF",
        "#FF2121",
        "#FF93C4",
        "#FF8135",
        "#FFF609",
        "#249CA3",
        "#78DC52",
        "#003FAD",
        "#87F2FF",
        "#E3A591",
        "#A4839F",
        "#5F5F5F",
        "#E5CDC4",
        "#91463d",
        "#000000"
    ]
}
```
