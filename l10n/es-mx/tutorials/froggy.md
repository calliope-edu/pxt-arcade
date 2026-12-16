# El tiempo vuela
### @explicitHints true

## {Introducción @showdialog}

¿Listo para programar un juego corto y divertido con un temporizador?

¡Vamos allá!

![Imagen animada de una rana que intenta atrapar una mosca](/static/tutorials/froggy/frog.gif "¿Puedes ayudar a la rana a atrapar la mosca?" )


## {2. Añade un fondo}

**Antes de añadir una rana, necesita un sitio donde sentarse 🐸**

---

- :tree: Toma de la categoría ``||scene:Escenario||``<br/>
``||scene: establecer imagen de fondo a [ ]||``<br/>
y encájalo en el contenedor<br/>
``||loops(noclick):al inicio||`` que ya está en el área de trabajo.

~hint ¿Quieres otra cosa?💡

---

Si no quieres usar el fondo que viene puesto, haz clic en la imagen
y podrás dibujar algo nuevo. O cambia arriba a la pestaña **Galería**
y elige un fondo que ya esté hecho.

hint~

- :mouse pointer: Haz clic en **Siguiente** cuando estés listo para la siguiente instrucción.

#### ~ tutorialhint

```blocks
//@highlight
scene.setBackgroundImage(flies_imgs.background)
```

## {3. Añade un sprite}

**¡Es hora de un héroe!**

---

- :paper plane: Arrastra desde ``||sprites:Objetos||`` el bloque<br/>
``||variables(sprites):fijar [frog] a objeto [ ] de tipo [Jugador]||``<br/>
**al final** del contenedor<br/>
``||loops(noclick):al inicio||``.

~hint ¿No quieres esta rana?💡

---

Si no quieres usar nuestra rana, puedes hacer clic en la imagen de la rana en el área de trabajo
y dibujar algo nuevo. O cambia a la pestaña **Galería** y
elige otra cosa.

hint~

#### ~ tutorialhint

```blocks
scene.setBackgroundImage(flies_imgs.background)
//@highlight
let frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
```

## {4. Pruébalo}

**Mira tu ventana de juego abajo a la derecha.**

---

¿Está tu rana donde quieres? Si no, puedes cambiarlo en el siguiente paso.


## {5. Fija la posición}

- :paper plane: Si no te gusta dónde ha aparecido tu sprite, encaja un bloque<br/>
``||sprites:establecer [frog] en la posición x [80] y [60]||``<br/>
**al final** del contenedor<br/>
``||loops(noclick):al inicio||``.


- :mouse pointer: Prueba distintos valores de **x** (horizontal) y/o **y** (vertical) hasta que tu sprite aparezca donde quieres.


```validation.local
# BlocksExistValidator
* Enabled: false
```

#### ~ tutorialhint

```blocks
let frog: Sprite = null
scene.setBackgroundImage(flies_imgs.background)
frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
//@highlight
frog.setPosition(85, 80)
```

## {6. Añade una mosca}

**😋 Hora de merendar** <br/>
La rana necesita algo de comer.

---

- :paper plane: Encaja un bloque <br/>
``||variables(sprites):fijar [fly] a objeto [ ] de tipo [Comida]||``<br/>
**al final** del contenedor<br/>
``||loops(noclick):al inicio||``.


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```

#### ~ tutorialhint

```blocks
let frog: Sprite = null
let fly: Sprite = null
scene.setBackgroundImage(flies_imgs.background)
frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
frog.setPosition(85, 80)
//@highlight
fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


## {7. Ponla en movimiento}

**😴 No tiene gracia si la mosca se queda quieta**

---

- :paper plane: Para que la mosca se mueva, encaja un bloque <br/>
``||sprites:ajustar la velocidad de [fly] a vx [200] vy [100]||`` <br/>
**al final** del contenedor <br/>
``||loops(noclick):al inicio||``.

_💡 Puedes ajustar la velocidad y la dirección de tu mosca con estos números.
Cualquier valor entre 100 y 200 es divertido._


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


#### ~ tutorialhint

```blocks
let frog: Sprite = null
let fly: Sprite = null
scene.setBackgroundImage(flies_imgs.background)
frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
frog.setPosition(85, 80)
fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
//@highlight
fly.setVelocity(200, 100)
```



## {8. Pruébalo}

**👀 Vuelve a probar tu juego**

---

¿Hace lo que esperabas? ¿Se ha ido la mosca de la pantalla demasiado rápido para verla?


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


## {9. Rebota}

**🕐 Eso no ha durado mucho**

Para que la rana tenga una oportunidad justa, la mosca debe quedarse en la pantalla.

---

- :paper plane: Toma de ``||sprites:Objetos||`` un bloque <br/>
``||sprites:fijar [fly] rebotar en la pared <activado>||`` <br/>
y encájalo **al final** del contenedor <br/>
``||loops(noclick):al inicio||``. <br/>


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


#### ~ tutorialhint

```blocks
let frog: Sprite = null
let fly: Sprite = null
scene.setBackgroundImage(flies_imgs.background)
frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
frog.setPosition(85, 80)
fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
fly.setVelocity(200, 100)
//@highlight
fly.setBounceOnWall(true)
```


## {10. Pulsa el botón}

**¡Queremos pulsar el botón para atrapar la mosca!**

---

- :game: Arrastra desde ``||controller:Controles||`` el bloque <br/>
``||controller:cuando botón [A] [presionado]||`` <br/>
a **una zona vacía** del área de trabajo. <br/>

- :random: Pon dentro del nuevo contenedor<br/>
``||controller(noclick):cuando botón [A] [presionado]||``<br/>
un bloque<br/>
``||logic:si <verdadero> entonces / si no||``<br/>
(de la categoría ``||logic:Lógica||``).


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


#### ~ tutorialhint

```blocks
//@highlight
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    //@highlight
    if (true) {
    } else {
    }
})
```

## {11. ¿La has pillado?}

- :paper plane: Toma de ``||sprites:Objetos||`` el bloque <br/>
``||sprites:<[frog] coincide con [fly]>||`` <br/>
y ponlo en lugar de **`<true>`** en el bloque <br/>
``||logic(noclick):si <verdadero> entonces / si no||``. <br/>


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


#### ~ tutorialhint

```blocks
let frog: Sprite = null
let fly: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    //@highlight
if (frog.overlapsWith(fly)) {
    } else {
    }
})
```


## {12. Busca moscas}

Cuando pulsamos el botón Ⓐ, puede pasar una de dos cosas:
1. La mosca se superpone con la rana y ganamos el juego con un aperitivo
2. La mosca no se superpone con la rana y nuestro jugador pierde una vida

---

- :circle: Para el primer caso, arrastra<br/>
``||game:fin del juego <GANAR>||``<br/>
a la parte de arriba del bloque<br/>
``||logic:si <frog coincide con fly> entonces / si no||``.

- :id card: Para el segundo caso, arrastra<br/>
``||info:cambiar vidas por -1||``<br/>
a la parte de abajo (**si no**) del bloque<br/>
``||logic:si <frog coincide con fly> entonces / si no||``.

~hint No veo ninguna parte (si no) 🤷🏽‍♀️

---

Hay dos tipos de contenedores <br/>
``||logic(noclick):si <verdadero>||``<br/>
entre los que puedes elegir:
```block
if (true) {
    } 
```
o
```block
if (true) {
    } else {
    }
```

Si ves el primero, haz clic abajo en el signo más blanco **(+)**
y se convertirá en el segundo.


hint~


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


#### ~ tutorialhint

```blocks
let frog: Sprite = null
let fly: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (frog.overlapsWith(fly)) {
        //@highlight
        game.gameOver(true)
    } else {
        //@highlight
        info.changeLifeBy(-1)
    }
})
```


## {Paso 13}

**👀 Prueba tu juego en el simulador**

---

¿Qué tal? ¿Pierdes una vida si la mosca no está sobre la rana cuando pulsas (A)? ¿Ganas el juego si sí lo está?


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


## {Paso 14}

**⌚ No llegues tarde**

Hazlo más emocionante añadiendo una cuenta regresiva.

---

- :id card:  Toma de ``||info:Información||`` el bloque<br/>
``||info:iniciar cuenta atrás [10] (s)||``<br/>
y arrástralo al final del contenedor<br/>
``||loops:al inicio||``.<br/>

¡Ahora tienes exactamente 10 segundos para atrapar la mosca antes de que termine el juego!


```blockconfig.local
let fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
```


#### ~ tutorialhint

```blocks
let frog: Sprite = null
let fly: Sprite = null
scene.setBackgroundImage(flies_imgs.background)
frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
frog.setPosition(85, 80)
fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
fly.setVelocity(200, 100)
fly.setBounceOnWall(true)
//@highlight
info.startCountdown(10)

```



## {Paso 15}

**🎉 ¡Enhorabuena!**

---

¡Has creado un juego que pone a prueba tus reflejos!

Cuando termines de programar, haz clic en **Listo** para compartirlo con tu familia y tus amigos, o
echa un vistazo a los retos de abajo para cambiar tu juego.

---

- :question:  Añade un bloque que cambie el número de vidas con las que empiezas.

- :question:  En lugar de empezar con una mosca, empieza con tres y haz que desaparezca una cada vez que pierdas una vida.

- :question:  Cambia el tema para que, en lugar de una rana atrapando moscas, ¡pase algo totalmente distinto!


```validation.global
# BlocksExistValidator
```

```blockconfig.global
let fly: Sprite = null
let frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
frog.setPosition(80, 60)
info.startCountdown(10)
fly.setVelocity(200, 100)
fly.setBounceOnWall(true)
scene.setBackgroundImage(flies_imgs.background)

controller.A.onEvent(ControllerButtonEvent.Pressed, function () { })
frog.overlapsWith(fly)
if (false) { } else { }
game.gameOver(true)

let list = sprites.allOfKind(SpriteKind.Food)
list.pop().destroy()
for (let index = 0; index <= 4; index++) {

}
for (let index = 0; index < 4; index++) {

}
```


```package
flies_imgs=github:kiki-lee/flies_imgs#v0.0.3
```

```ghost
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (frog.overlapsWith(fly)) {
        game.gameOver(true)
    } else {
        info.changeLifeBy(-1)
    }
})
let frog: Sprite = null
let fly: Sprite = null
scene.setBackgroundImage(flies_imgs.background)
frog = sprites.create(flies_imgs.frog, SpriteKind.Player)
frog.setPosition(85, 80)
info.startCountdown(10)
info.setLife(3)
fly = sprites.create(flies_imgs.fly, SpriteKind.Food)
fly.setVelocity(200, 100)
fly.setBounceOnWall(true)

list = sprites.allOfKind(SpriteKind.Food)
    list.pop().destroy()
    for (let index = 0; index <= 4; index++) {

    }
    for (let index = 0; index < 4; index++) {

    }
    music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.UntilDone)
music.play(music.createSong(hex`0078000408020100001c00010a006400f4016400000400000000000000000000000000050000041e0000000400012a04000800012708000c00012410001400012218001c000120`), music.PlaybackMode.UntilDone)
music.play(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)

```
