# Introducción a MakeCode Arcade
### @explicitHints true
### @hideDone true

## {Introducción @unplugged}

![Mono entusiasmado](/static/skillmap/interface/monkey.png "¡El mono entusiasmado está listo!" )

**¿Listo para programar tus propios juegos?**

En este tutorial aprenderás a:
- seguir las instrucciones del tutorial
- encontrar bloques en la caja de herramientas
- construir código en el área de trabajo
- ejecutar tu proyecto en la pantalla de juego integrada

¡Muy pronto tendrás tu propio juego de Arcade!


## {Paso 1}

**⭐Bienvenido⭐**

Acabas de descubrir la parte más importante de un tutorial: **¡leer las instrucciones!**

- :info: A veces tendrás que bajar para leer todas las instrucciones.

- :arrow right: Cuando estés listo para el siguiente paso, haz clic en **Siguiente**.



## {Paso 2}

Nos gusta esconder información extra en "cajas de pistas" para que las instrucciones sean más cortas.

- :mouse pointer: Haz clic en la caja de pistas de abajo para ver qué hay dentro.

~hint Haz clic aquí para ver una pista 🕵🏽

---

**¡Enhorabuena!**

¡Has encontrado una pista!

hint~


A veces te enseñamos los bloques recomendados para un paso.

- :mouse pointer: Haz clic abajo en el botón redondo de la bombilla para ver un ejemplo.




#### ~ tutorialhint
```blocks
game.splash("You found me!")
```



## {Usa el área de trabajo}

En tu [__*área de trabajo*__](#workIt "La zona donde construyes el código")
unes bloques de código para crear tu programa.

---

- :mouse pointer:  Haz clic dentro del bloque ``||game(noclick):mostrar " "||`` que ya está en el área de trabajo
y **cambia la frase** por algo más emocionante.

~hint ¿Qué es el área de trabajo? 🕵🏽

---

![El área de trabajo](/static/tutorials/interface/workspace.png " " )

El **área de trabajo** es la zona a la derecha de la caja de herramientas donde construyes tu programa.

La computadora solo ejecuta los bloques que están unidos en el área de trabajo.

hint~


#### ~ tutorialhint
```blocks
game.splash("I like bananas!")
```


## Conoce los bloques  @showdialog

Puedes arrastrar bloques desde la [__*caja de herramientas*__](#tools "La barra a la izquierda de tu área de trabajo con las categorías de bloques."), <br/>
unirlos, duplicarlos y borrarlos.

Sigue para aprender más sobre los bloques.

![Animación de bloques](/static/skillmap/interface/use_blocks.gif "Los bloques aparecen, se duplican y se borran." )



## {Tu caja de herramientas}

**Los bloques no siempre están ya en el área de trabajo.**

Cuando tengas que añadir un bloque, te lo enseñaremos como una imagen como esta:
```block
game.splash(" ")
```
o como texto resaltado, así:<br/>
 ``||game:mostrar " "||``<br/>



~hint ¿Quieres ver algo genial? 🕵🏽

---

Cuando tengas que encontrar un bloque en la caja de herramientas y usemos texto resaltado en la instrucción, puedes hacer clic en el texto de color. Así se abrirá automáticamente la categoría correcta de la caja de herramientas.

¡Pruébalo ahora y haz clic en el bloque de abajo!<br/>

``||game:mostrar " "||``<br/>

hint~



## {Tu caja de herramientas 2}

**Vamos a ver cómo funciona**

- :tree:  Busca el bloque<br/>
``||scene:establecer color de fondo a [ ]||``<br/>
y encájalo **arriba del todo** dentro del contenedor<br/>
``||loops(noclick):al inicio||``<br/>
que ya está en el área de trabajo.

- :paint brush:  Haz clic en el cuadrado vacío y elige tu color favorito para el fondo.

#### ~ tutorialhint
```blocks
scene.setBackgroundColor(7)
game.splash("My monkey is better than yours")
```



## {La excepción}

Si no encuentras el bloque, haz clic en el texto resaltado y se abrirá la categoría correcta.

- :paper plane:  Encaja
<br/>``||variables(sprites):fijar [miSprite] a objeto [ ] de tipo [Jugador]||``<br/>
**al final** del contenedor <br/>
``||loops(noclick):al inicio||``.


- :paint brush:  Haz clic en el cuadro vacío para dibujar un [__*sprite*__](#sprote "Una imagen 2D que se mueve por la pantalla"),
 o cambia a la **Galería** y elige uno de los nuestros.


 ~hint ¿Qué es un sprite? 🕵🏽

---

En Arcade, cada personaje o imagen que hace algo se llama **SPRITE**.

Los sprites tienen propiedades que puedes usar y cambiar, como el tamaño, la posición y la duración de vida.

hint~


#### ~ tutorialhint

```blocks
scene.setBackgroundColor(5)
game.splash("My monkey is better than yours")
let miSprite = sprites.create(img`
. . . . . f f f f f . . . . . .
. . . . f e e e e e f . . . . .
. . . f d d d d d d e f . . . .
. . f d f f d d f f d f f . . .
. c d d d e e d d d d e d f . .
. c d c d d d d c d d e f f . .
. c d d c c c c d d d e f f f f
. . c d d d d d d d e f f b d f
. . . c d d d d e e f f f d d f
. . . . f f f e e f e e e f f f
. . . . f e e e e e e e f f f .
. . . f e e e e e e f f f e f .
. . f f e e e e f f f f f e f .
. f b d f e e f b b f f f e f .
. f d d f f f f d d b f f f f .
. f f f f f f f f f f f f f . .
`, SpriteKind.Player)


```




## {Ventana de juego}

Mientras programas, mira de vez en cuando tu [__*ventana de juego*__](#gamez "Simulador de juego que muestra el resultado de tu código").

- :binoculars: Mira la ventana de juego. <br/>
¿Ves un mensaje que tienes que cerrar? ¿Y ves después el sprite que has elegido?


![Busca la ventana de juego abajo a la derecha](/static/skillmap/assets/game-window.png "Haz clic en la ventana de juego pequeña para abrir la ventana de juego grande.")






## Bloques contenedores  @showdialog

Esto es un [__*bloque contenedor*__](#blockIt "Bloque que contiene otros bloques").


Los bloques contenedores tienen un borde plano arriba y abajo y un hueco en el medio
donde caben otros bloques. Los bloques contenedores deciden cuándo se ejecuta el código que tienen dentro.

Aquí tienes un ejemplo:

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})
```

_(Este bloque ejecuta código cuando se pulsa el botón A.)_





## {Usa un bloque contenedor}

- :game:   Busca el contenedor<br/>
``||controller:cuando botón [A] presionado ||`` <br/>
y arrástralo a **una zona vacía** del área de trabajo.



#### ~ tutorialhint

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    let miSprite: Sprite = null
})
```



## Bloques normales  @showdialog

Después vienen los [__*bloques normales*__](#sBlockIt "Bloques de una línea que forman la mayoría de los programas").

Los bloques normales son bloques de una línea con muescas arriba y abajo con las que
se enganchan a otras piezas. Se ejecutan dentro del contenedor en el que están,
en orden, de arriba abajo.

Aquí tienes un ejemplo de bloque normal:

```block
let miSprite: Sprite = null;
miSprite.startEffect(effects.spray)
```

_(Este bloque hace que salga agua del centro de tu sprite.)_




## {Bloques normales 2}

- :paper plane:   Busca un bloque <br/>
``||sprites:[miSprite] empieza [spray] efecto ⊕||``<br/>
y encájalo en el contenedor  <br/>
``||controller(noclick):cuando botón [A] presionado||``<br/>
que ya está en tu área de trabajo... ¡y luego elige un efecto nuevo!

- :mouse pointer:   Haz clic en el **+** a la derecha del nuevo bloque para desplegar
una opción extra.



#### ~ tutorialhint
```blocks
let miSprite: Sprite = null;

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    miSprite.startEffect(effects.confetti, 500)
})
```



## Bloques de valor  @showdialog

Por último, están los [__*bloques de valor*__](#aBlockIt "piezas especiales que dan valores a otros bloques").
Los bloques de valor son piezas especiales que añaden información
a otros bloques. A veces son puntiagudos y a veces redondeados,
pero siempre necesitan otro bloque en el que encajar. Los bloques de valor se parecen a esto:

![Bloques de valor](/static/skillmap/interface/parameter-blocks.png "Así es la forma de un bloque de valor" )

_💡 Los bloques de valor tienen formas distintas según
el tipo de información que dan. Cada valor solo encaja
en ciertos huecos._




## {Bloques de valor 2}


- :calculator:   Toma de la categoría ``||math:Matemáticas||`` un bloque de valor <br/>
``||math: elegir al azar entre [0] y [10]||``<br/>
y ponlo en lugar de **500**.

- :mouse pointer:   Cambia el rango aleatorio para que se elija un número entre **100** y **600**.



#### ~ tutorialhint
```blocks
let miSprite: Sprite = null;

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
  miSprite.startEffect(effects.confetti, randint(100,600))
}
```






## {Hora de jugar}

**🕹️ Hora de jugar 🕹️**

- :binoculars: Mira la ventana de juego. <br/>

Haz clic en el botón **Ⓐ** (o en la barra espaciadora) para cerrar el mensaje.

¡Sigue haciendo clic en **Ⓐ** para ver tus efectos!





## {Todo junto}

**🎨 Ahora te toca ser creativo 🎨**

Echa un vistazo a todos los demás bloques de la caja de herramientas.

No pasa nada si no sabes qué hacen todos.
¡Pruébalos y mira qué pasa!

---

_💡 Prueba tu juego cada pocos pasos para asegurarte
de que se comporta como quieres._




## {Final @unplugged}

**🎈 ¡Enhorabuena! 🎈**

¡Has terminado el tutorial **"Introducción a MakeCode Arcade"**!<br/>
Ahora puedes crear cosas increíbles en Microsoft MakeCode Arcade.

---

¿Qué quieres hacer ahora?

|      |      |      |       |      |
|:----:|--|:----:|--|:----:|
| [![Skillmap](/static/tutorials/interface/skillmap.png)](--skillmap#docs:/skillmap/dino) | &emsp;&emsp; | [![Tutorial1](/static/tutorials/interface/tutorial.png)](#tutorial:/tutorials/turkey-jr) | &emsp;&emsp; | [![Volver al inicio](/static/tutorials/interface/home.png)](/) |
| [**Prueba un skillmap**](--skillmap#docs:/skillmap/dino) | | [**Nuevo tutorial**](#tutorial:/tutorials/chase-the-pizza) | | [**Volver al inicio**](/) | |



```ghost
let miSprite: Sprite = null;
miSprite.startEffect(effects.spray)
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("The little unicorn walked into the meadow.", DialogLayout.Top)
    scene.cameraShake(4, 500)
})
scene.setBackgroundColor(9)
scene.setBackgroundImage()
miSprite.x += 0
effects.confetti.startScreenEffect()
effects.confetti.endScreenEffect()
miSprite.setPosition(70, randint(100, 600))
for (let index = 0; index < 4; index++) {
    controller.moveSprite(miSprite)
    music.setVolume(20)
    music.playMelody("- - - - - - - - ", 120)
}
game.onUpdateInterval(5000, function () {
    if (game.askForString("Continue?") == "Y" || game.askForString("Continue?") == "y") {
        miSprite.say(":)")
    }
    game.splash("")
})
music.setVolume(20)

controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    scene.setBackgroundImage(assets.image`into_forever_album_cover`)
    thisSong = music.createSong(assets.song`into_the_forever`)
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    music.stopAllSounds()
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    music.play(thisSong, music.PlaybackMode.LoopingInBackground)
})
controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    scene.setBackgroundImage(assets.image`perfect_society_album_cover`)
    thisSong = music.createSong(assets.song`perfectSociety`)
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    scene.setBackgroundImage(assets.image`once_more_album_art`)
    thisSong = music.createSong(assets.song`once_more`)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    scene.setBackgroundImage(assets.image`i_am_groot_album_cover`)
    thisSong = music.createSong(assets.song`i_am_groot`)
})
let thisSong: music.Playable = null
scene.setBackgroundImage(assets.image`Zune`)

    if (thisSong) {
        music.play(thisSong, music.PlaybackMode.LoopingInBackground)
    }
```


```template
game.splash("¡Estos bloques están en tu área de trabajo!")

```
