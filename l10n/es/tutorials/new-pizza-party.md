# Fiesta de pizza
### @explicitHints true


## Introducción a Fiesta de pizza @showdialog

¿Estás listo para programar una fiesta de pizza?

¡Sigue este tutorial y crea tu propia experiencia multijugador para jugar en línea con tu familia y tus amigos!



![Jugar a Fiesta de pizza](https://makecode.com/api/_h9zXUDJP47oF/thumb "¡Puedes jugar con hasta 4 personas!")





## {2. Tu primer bloque}

**¡Conoce a los personajes!**

Ya hemos cargado las imágenes de todos los personajes en un arreglo.

Así el programa sabe qué imagen
tiene que dar a cada jugador.


~hint ¿Qué es un arreglo?🕵🏽

---

En informática, un **ARREGLO** es una lista ordenada de elementos.

Le damos un nombre a esa lista para poder sacar elementos de ella más tarde.

En nuestro programa, por ejemplo, hemos llamado a la lista **characters**.
Si quisiéramos voltear en horizontal la primera imagen de esta lista, podríamos añadir a nuestro programa un bloque
como este:


```block
let characters: Image[] = []
characters[0].flipX()
```

hint~


#### ~ tutorialhint

```blocks
let characters: Image[] = []

characters = [
newpizzaassets.red,
newpizzaassets.blue,
newpizzaassets.orange,
newpizzaassets.green
]
```




## {3. Se abre el telón}

**Vamos a decidir dónde ocurre el juego.**

- :tree: Abre la categoría ``||scene:Escenario||`` y arrastra <br/>
``||scene:fijar imagen de fondo a [ ]||``<br/>
**al final** del contenedor<br/>
``||loops(noclick): al iniciar||`` <br/>
que ya está en el área de trabajo.

💡 _Si quieres otro fondo, haz clic en la imagen del bloque y elige uno nuevo de la **Galería**._




#### ~ tutorialhint

```blocks
let characters: Image[] = []

characters = [
newpizzaassets.red,
newpizzaassets.blue,
newpizzaassets.orange,
newpizzaassets.green
]

//@highlight
scene.setBackgroundImage(newpizzaassets.city)
```




## {4. Fijar jugadores}

**Añade al jugador 1**

- :suitcase: Abre la categoría ``||pizza:Pizza||`` y arrastra <br/>
``||pizza:fijar juego para [1] jugadores con [characters]||``<br/>
**al final** del contenedor<br/>
``||loops(noclick): al iniciar||`` <br/>
que ya está en el área de trabajo.


~hint ¿Categoría Pizza? 🍕

---

En algunos tutoriales verás categorías propias que no existen en el editor normal. Estas categorías son **extensiones**.

Cualquiera puede crear bloques especiales que otras personas pueden añadir a su caja de herramientas como extensión. Como desde un tutorial no podemos entrar en la galería de **Extensiones**, las categorías que necesitas ya están en la caja de herramientas.

Si algún día quieres usar la categoría ``||pizza:Pizza||`` en otro tutorial, consigue el enlace para compartir de este proyecto terminado. ¡Así podrás importar los bloques de este tutorial a otro proyecto!

hint~





#### ~ tutorialhint

```blocks
let characters: Image[] = []

characters = [
newpizzaassets.red,
newpizzaassets.blue,
newpizzaassets.orange,
newpizzaassets.green
]
scene.setBackgroundImage(newpizzaassets.city)
//@highlight
pizza.setPlayersWith (characters, 1)
```



## {5. ¡Prueba tu juego!}


- :binoculars: Mira tu proyecto en la ventana del juego para ver lo que hace tu código.

Deberías ver en la ventana del juego un único sprite que se parece a la primera imagen de tu arreglo.

**Haz clic en la ventana del juego e intenta mover tu _sprite_ con las flechas o el joystick.**


~hint ¿Qué es un sprite? 💡

---

En Arcade, cada personaje o imagen que hace algo se llama **SPRITE**.

Los sprites tienen propiedades que puedes usar y cambiar, por ejemplo su tamaño, su posición y su tiempo de vida.

Nuestros jugadores también serán sprites.

hint~




## {6. Más jugadores}

**Añade más jugadores.**

- :game: Arrastra de la categoría ``||mp:Multijugador||`` el paquete <br/>
``||mp:cuando [thisPlayer] [conectado]||`` <br/>
a una zona **vacía** del área de trabajo. <br/>

Ahora, cuando se unan más jugadores, aparecerán más sprites en la ventana del juego.

**Pruébalo haciendo clic en los iconos de jugador que hay a la izquierda de la ventana del juego.**

![Probar con los botones de jugador a la izquierda de la ventana del juego](/static/tutorials/pizza-party/players1.png "Una imagen que resalta los iconos de jugador")



#### ~ tutorialhint

```blocks
//@highlight
mp.onControllerEvent(ControllerEvent.Connected, function (thisPlayer) {
    pizza.setPlayersWith(characters, mp.getPlayerProperty(thisPlayer, mp.PlayerProperty.Number))
})
```



## {7. Añadir pizza}

**¡Que vuele la pizza!**

- :circle: Abre la categoría ``||game:Juego||`` y arrastra el paquete<br/>
``||game: al actualizar el juego cada [500] ms||``<br/>
a una zona **vacía** del área de trabajo.


- :mouse pointer: Haz clic en el cuadrado de la imagen del paquete si quieres elegir otro trozo de pizza de la **Galería**.



#### ~ tutorialhint

```blocks
//@highlight
game.onUpdateInterval(500, function () {
    proyectil = sprites.createProjectileFromSide(img`
        . . . . . . b b b b . . . . . .
        . . . . . . b 4 4 4 b . . . . .
        . . . . . . b b 4 4 4 b . . . .
        . . . . . b 4 b b b 4 4 b . . .
        . . . . b d 5 5 5 4 b 4 4 b . .
        . . . . b 3 2 3 5 5 4 e 4 4 b .
        . . . b d 2 2 2 5 7 5 4 e 4 4 e
        . . . b 5 3 2 3 5 5 5 5 e e e e
        . . b d 7 5 5 5 3 2 3 5 5 e e e
        . . b 5 5 5 5 5 2 2 2 5 5 d e e
        . b 3 2 3 5 7 5 3 2 3 5 d d e 4
        . b 2 2 2 5 5 5 5 5 5 d d e 4 .
        b d 3 2 d 5 5 5 d d d 4 4 . . .
        b 5 5 5 5 d d 4 4 4 4 . . . . .
        4 d d d 4 4 4 . . . . . . . . .
        4 4 4 4 . . . . . . . . . . . .
        `, randint(-100, 100), randint(-100, 100))
})
```




## {8. Mira}


- :binoculars: Vuelve a mirar tu proyecto.

¡Debería haber pizza volando por todas partes!

~hint ¿Por qué pasa esto? 🤷🏽‍♂️

---

Veamos los bloques que acabas de añadir.

---

<br/>
Este bloque de **evento** lanza una acción cada 500 milisegundos. (Es decir, cada medio segundo se ejecuta el código de este contenedor).


```block
game.onUpdateInterval(500, function () { })
```

---

<br/>
Este bloque dispara el **proyectil** que elijas desde el borde de la pantalla, con una **velocidad** que se elige al azar en cada vuelta.


```block
    proyectil = sprites.createProjectileFromSide(img`
        . . . . . . b b b b . . . . . .
        . . . . . . b 4 4 4 b . . . . .
        . . . . . . b b 4 4 4 b . . . .
        . . . . . b 4 b b b 4 4 b . . .
        . . . . b d 5 5 5 4 b 4 4 b . .
        . . . . b 3 2 3 5 5 4 e 4 4 b .
        . . . b d 2 2 2 5 7 5 4 e 4 4 e
        . . . b 5 3 2 3 5 5 5 5 e e e e
        . . b d 7 5 5 5 3 2 3 5 5 e e e
        . . b 5 5 5 5 5 2 2 2 5 5 d e e
        . b 3 2 3 5 7 5 3 2 3 5 d d e 4
        . b 2 2 2 5 5 5 5 5 5 d d e 4 .
        b d 3 2 d 5 5 5 d d d 4 4 . . .
        b 5 5 5 5 d d 4 4 4 4 . . . . .
        4 d d d 4 4 4 . . . . . . . . .
        4 4 4 4 . . . . . . . . . . . .
        `, randint(-100, 100), randint(-100, 100))

```


hint~


~hint ¡Háblame de los eventos! 🕵🏿‍♂️

---

Los **EVENTOS** son cosas que pueden pasar (o no) mientras se ejecuta el código.
Un jugador puede pulsar un botón, un temporizador puede terminar o un sprite puede superponerse con otro.

En Arcade puedes asignar una acción especial a cada uno de estos eventos.

hint~


~hint ¿Qué son los proyectiles? 🕵️

---

En MakeCode Arcade, los **PROYECTILES** son sprites que se mueven solos,
a menudo en grandes cantidades.

Los proyectiles tienen propiedades extra que los sprites normales no tienen.
Por ejemplo, se destruyen solos en cuanto salen de la pantalla, para que
el ordenador no se sobrecargue.

hint~


~hint ¿Qué es la velocidad? 🕵🏻‍♀️

---

La **VELOCIDAD** (en inglés, velocity) indica lo rápido que se mueve algo en una dirección concreta.

En MakeCode hay velocidad en dos direcciones: **vx** y **vy**.

El campo **vx** representa la velocidad hacia la izquierda y la derecha.<br/>

_Velocidad en la dirección x (horizontal)_

- Un **vx** mayor que 0 mueve algo hacia la derecha.
- Un **vx** menor que 0 mueve algo hacia la izquierda.
- Un **vx** de 0 no cambia la posición.


El campo **vy** representa la velocidad hacia arriba y hacia abajo.<br/>

_Velocidad en la dirección y (vertical)_

- Un **vy** mayor que 0 mueve algo hacia abajo.
- Un **vy** menor que 0 mueve algo hacia arriba.
- Un **vy** de 0 no cambia la posición.

hint~



## {9. Añadir puntos}

**Da puntos cuando un jugador se superpone con un proyectil.**

- :paper plane: Abre la categoría ``||sprites:Objetos||`` y arrastra el paquete<br/>
``||sprites:cuando el [sprite] de tipo [Jugador] se superpone...||``
<br/>a una zona **vacía** del área de trabajo.


~hint ¿Qué hace este paquete? 🤷🏽‍♂️

---

Veamos los bloques que acabas de añadir.

---

<br/>
Este bloque de **evento** lanza una acción cada vez que uno de tus sprites de jugador se superpone con un sprite de proyectil. (Es decir, siempre que un personaje toca la pizza).

```block
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) { })
```

---

<br/>
Este bloque destruye el sprite de pizza con el que se ha superpuesto (otroSprite). Además,
la imagen se deshace con un efecto especial.

```block
    sprites.destroy(otroSprite, effects.disintegrate, 100)
```


---

<br/>
Este bloque le da un punto al jugador que ha tocado la pizza.

```block
    mp.changePlayerStateBy(mp.getPlayerBySprite(sprite), MultiplayerState.score, 1)
```


hint~


#### ~ tutorialhint

```blocks
//@highlight
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    sprites.destroy(otroSprite, effects.disintegrate, 100)
    mp.changePlayerStateBy(mp.getPlayerBySprite(sprite), MultiplayerState.score, 1)
})
```




## {10. ¡A probar!}


- :binoculars: ¡Prueba tu proyecto!

Usa los iconos de multijugador para probar tu juego con cada jugador.

Cada personaje debería ganar un punto cuando toca una pizza.





## {11. ¡Quien llegue primero a 20, gana!}

**¡Quien consiga primero 20 puntos, gana!**

- :users: Abre la categoría ``||mp:Multijugador||`` y arrastra el paquete<br/>
``||mp:cuando puntuación [20] para [thisPlayer]||``
<br/>a una zona **vacía** del área de trabajo.


~hint ¿Qué hace este paquete? 🤷🏽‍♂️

---

Veamos los bloques que acabas de añadir.

---

<br/>
Este bloque de **evento** lanza una acción en cuanto la puntuación de un jugador llega a 20. 

```block
mp.onScore(20, function (thisPlayer) { })
```

---

<br/>
Este bloque hace que el juego termine enseguida con una victoria.

```block
    game.gameOver(true)
```


hint~


#### ~ tutorialhint

```blocks
//@highlight
mp.onScore(20, function (thisPlayer) {
    game.gameOver(true)
})
```





## {12. ¡Dale caña!}

**¡Vamos a darle un poco de caña!**

Hagamos el juego algo más emocionante: los sprites podrán apartarse a empujones.

- :group: Abre la categoría ``||mp:Multijugador||`` y arrastra el paquete<br/>
``||mp:cuando botón [A] [presionado] para [jugador]||``
<br/>a una zona **vacía** del área de trabajo.


~hint ¿Qué hace este paquete? 🤷🏽‍♂️

---

Veamos los bloques que acabas de añadir.

---

<br/>
Este bloque de **evento** lanza una acción cuando un jugador pulsa el botón A.

```block
mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player) {})
```

---

<br/>
Este bloque cambia el tipo del jugador que ha pulsado el botón A a **Enemy**. Eso también significa que ese jugador ya no puede ganar puntos con la pizza.

```block
    mp.getPlayerSprite(player).setKind(SpriteKind.Enemy)
```

---


hint~


#### ~ tutorialhint

```blocks
mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player) {
    mp.getPlayerSprite(player).setKind(SpriteKind.Enemy)
})
```





## {13. El empujón}

Aquí añadimos el código que le quita un punto a otro jugador cuando el nuevo Enemy choca con él. 


- :paper plane: Abre la categoría ``||sprites:Objetos||`` y arrastra el paquete<br/>
``||sprites:cuando el [sprite] de tipo [Enemigo] se superpone [otroSprite] del tipo [Jugador]||``
<br/>a una zona **vacía** del área de trabajo.


~hint ¿Qué hace este paquete? 🤷🏽‍♂️

---

Veamos los bloques que acabas de añadir.

---

<br/>
Este bloque de **evento** lanza una acción cuando el nuevo Enemy se superpone con un Player.

```block
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {  })
```

---

<br/>
Este código hace que parezca que la cámara tiembla 4 píxeles durante medio segundo.

```block
        scene.cameraShake(4, 500)
```

---

<br/>
Este bloque le quita un punto al sprite del jugador.

```block
        mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
```

<br/>
Este bloque vuelve a convertir al Enemy en un Player para que el juego pueda continuar.

```block
    let sprite: Sprite = null
       sprite.setKind(SpriteKind.Player)
```

---


hint~

#### ~ tutorialhint

```blocks
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
    sprite.setKind(SpriteKind.Player)
})
```

```blockconfig.local
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
    sprite.setKind(SpriteKind.Player)
})
```





## {14. ¡A probar!}


- :binoculars: Prueba tu proyecto con dos o más jugadores.

Haz clic en el jugador verde junto a la ventana del juego y pulsa el botón (A) (o la barra espaciadora) antes de chocar con otro jugador. ¿Qué pasa?


📝 _Nota: si los dos jugadores que chocan pulsan la barra espaciadora (o el botón A), se anulan entre sí y nadie pierde puntos. ¡Tienes que seguir chocando con jugadores hasta que tiemble la cámara si quieres volver a ganar puntos!_


```blockconfig.local
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
    sprite.setKind(SpriteKind.Player)
})
```


## {15. Preparados, listos, ¡ya!}

Asegúrate de que todos estén listos antes de que empiece el juego: añade al principio del juego una pantalla de espera 
con efectos de sonido.

- :circle: Arrastra de la categoría ``||game:Juego||``<br/>
``||game:mostrar texto largo ["Press (A) when everyone is"]...||`` al final del contenedor <br/>
``||loops(noclick): al iniciar||`` <br/>
que ya está en el área de trabajo.


- :headphones: Arrastra de la categoría ``||music:Música||``<br/>
``||music:reproducir [canción ] [hasta que termine]||`` al final del contenedor <br/>
``||loops(noclick): al iniciar||`` <br/>
que ya está en el área de trabajo.

- :mouse pointer: Haz clic en el rectángulo vacío del bloque<br/>
``||music(noclick):reproducir canción...||`` y cambia a **Mis Activos** para elegir **countdown**.



```blockconfig.local
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
    sprite.setKind(SpriteKind.Player)
})
```

#### ~ tutorialhint

```blocks
let characters = [
newpizzaassets.red,
newpizzaassets.blue,
newpizzaassets.orange,
newpizzaassets.green
]
scene.setBackgroundImage(newpizzaassets.city)
pizza.setPlayersWith (characters, 1)
//@highlight
game.splash("Press (A) when everyone is", "ready to start the game")
//@highlight
music.play(music.createSong(assets.song`countdown`), music.PlaybackMode.UntilDone)


```





## {18. A probar}


- :binoculars: Prueba tu juego terminado.

Deberías poder ganar puntos atrapando pizza. En cuanto pulses el botón (A), la pizza debería pasar volando a tu lado sin más.

**Para divertirte todavía más: ¡inicia sesión y podrás jugar en línea con tus amigos!**


```blockconfig.local
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
    sprite.setKind(SpriteKind.Player)
})
```



## {¡Lo lograste!}

**🍕 ¡Qué pasada! 🍕**

¡Has terminado tu experiencia multijugador!

Cuando estés listo, inicia sesión y haz clic en **Listo** para empezar una partida multijugador en línea con hasta tres amigos.

**¿Quién conseguirá primero 20 puntos?**


```blockconfig.local
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
    sprite.setKind(SpriteKind.Player)
})
```


```blockconfig.global
game.onUpdateInterval(500, function () {
    proyectil = sprites.createProjectileFromSide(img`
        . . . . . . b b b b . . . . . .
        . . . . . . b 4 4 4 b . . . . .
        . . . . . . b b 4 4 4 b . . . .
        . . . . . b 4 b b b 4 4 b . . .
        . . . . b d 5 5 5 4 b 4 4 b . .
        . . . . b 3 2 3 5 5 4 e 4 4 b .
        . . . b d 2 2 2 5 7 5 4 e 4 4 e
        . . . b 5 3 2 3 5 5 5 5 e e e e
        . . b d 7 5 5 5 3 2 3 5 5 e e e
        . . b 5 5 5 5 5 2 2 2 5 5 d e e
        . b 3 2 3 5 7 5 3 2 3 5 d d e 4
        . b 2 2 2 5 5 5 5 5 5 d d e 4 .
        b d 3 2 d 5 5 5 d d d 4 4 . . .
        b 5 5 5 5 d d 4 4 4 4 . . . . .
        4 d d d 4 4 4 . . . . . . . . .
        4 4 4 4 . . . . . . . . . . . .
        `, randint(-100, 100), randint(-100, 100))
})

let characters: Image[] = []
pizza.setPlayersWith(characters, 1)
scene.setBackgroundImage(newpizzaassets.city)

mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player) {
    mp.getPlayerSprite(player).setKind(SpriteKind.Enemy)
})

mp.onControllerEvent(ControllerEvent.Connected, function (thisPlayer) {
    pizza.setPlayersWith(characters, mp.getPlayerProperty(thisPlayer, mp.PlayerProperty.Number))
})

sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    sprites.destroy(otroSprite, effects.disintegrate, 100)
    mp.changePlayerStateBy(mp.getPlayerBySprite(sprite), MultiplayerState.score, 1)
})

mp.changePlayerStateBy(mp.getPlayerBySprite(sprite), MultiplayerState.score, 1)

mp.onScore(20, function (thisPlayer) {
    game.gameOver(true)
})

game.splash("Press (A) when everyone is", "ready to start the game")

```




```template
let characters: Image[] = []

characters = [
newpizzaassets.red,
newpizzaassets.blue,
newpizzaassets.orange,
newpizzaassets.green
]


```



```ghost

mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player2) {
    mp.getPlayerSprite(player2).setKind(SpriteKind.Enemy)
})
mp.onControllerEvent(ControllerEvent.Connected, function (thisPlayer) {
    pizza.setPlayersWith(characters, mp.getPlayerProperty(thisPlayer, mp.PlayerProperty.Number))
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    sprites.destroy(otroSprite, effects.disintegrate, 100)
    mp.changePlayerStateBy(mp.getPlayerBySprite(sprite), MultiplayerState.score, 1)
})
mp.onScore(20, function (thisPlayer) {
    game.gameOver(true)
})
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    mp.changePlayerStateBy(mp.getPlayerBySprite(otroSprite), MultiplayerState.score, -1)
    sprite.setKind(SpriteKind.Player)
})
let proyectil: Sprite = null
let characters: Image[] = []
game.splash("Press (A) when everyone is", "ready to start the game")
characters = [
assets.image`red`,
assets.image`blue`,
assets.image`orange`,
assets.image`green`
]
scene.setBackgroundImage(newpizzaassets.city)
pizza.setPlayersWith(characters, 1)
music.play(music.createSong(assets.song`countdown`), music.PlaybackMode.UntilDone)
game.onUpdateInterval(500, function () {
    proyectil = sprites.createProjectileFromSide(assets.image`pep`, randint(-100, 100), randint(-100, 100))
})

```



```package
multiplayer
newpizzaassets=github:kiki-lee/new-pizza-assets#v0.0.3
```


```customts

//% color=#fe6e5f icon="\uf1ce"
namespace pizza {

    // Make sure not to remove later player when earlier player tested
    export let playersConnected=0;

    //% blockId=set_players
    //% block="fijar juego para $num jugadores con $list"
    //% num.defl=1
    //% list.shadow=variables_get
    //% list.defl=characters

    export function setPlayersWith(list: Image[], num: number) {
        if(num >= pizza.playersConnected){
            pizza.playersConnected = num;
            sprites.destroyAllSpritesOfKind(SpriteKind.Player)
            let xloc = [
            40,
            120,
            40,
            120
            ]
            let yloc = [
            30,
            30,
            90,
            90
            ]
            for (let index = 0; index < num; index++) {
                if (index + 1 <= list.length){
                    mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(list[index], SpriteKind.Player))
                    mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
                    mp.getPlayerSprite(mp.getPlayerByIndex(index)).setPosition(xloc.shift(), yloc.shift())
                    mp.getPlayerSprite(mp.getPlayerByIndex(index)).z = 1000
                    mp.moveWithButtons(mp.getPlayerByIndex(index))
                }
            }
        }
    }

    //% blockId=bump_sprite
    //% block="$thisSprite empuja a $thatSprite"
    //% thisSprite.shadow=variables_get
    //% thisSprite.defl=sprite
    //% thatSprite.shadow=variables_get
    //% thatSprite.defl=otroSprite
    export function bumpSprite(thisSprite: Sprite, thatSprite: Sprite) {
        thatSprite.setPosition((thisSprite.x + 80) % 160, thisSprite.y)
    }

}

namespace logic{
    /**
    * this just holds code
    */
    //% block="comprobar si se pulsa el botón A"  weight=300
    //% handlerStatement=1
    export function wrap1(handler: () => void) {
        handler();
    }
}


```

```simtheme
{
    "palette": [
        "#000000",
        "#FFFFFF",
        "#FF2121",
        "#FDD3E6",
        "#FB9556",
        "#FFF609",
        "#249CA3",
        "#78DC52",
        "#003FAD",
        "#87F2FF",
        "#726977",
        "#A4839F",
        "#5C406c",
        "#E5CDC4",
        "#AD7B76",
        "#000000"
    ]
}
```


```assetjson
{
  "assets.json": "",
  "images.g.jres": "{\n    \"EM~exxT809P9NBm_MJip\": {\n        \"data\": \"003c000408010204001c00100500640000041e000004000000000000000000000000000a000004120000000400012408000c00012410001400012407001c00020a006400f401640000040000000000000000000000000000000003060018001c000124\",\n        \"mimeType\": \"application/mkcd-song\",\n        \"displayName\": \"countdown\",\n        \"namespace\": \"mySongs.\"\n    },\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myImages\"\n    }\n}",
  "images.g.ts": "// Auto-generated code. Do not edit.\nnamespace myImages {\n\n    helpers._registerFactory(\"image\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"animation\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"song\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"EM~exxT809P9NBm_MJip\":\n            case \"countdown\":return hex`003c000408010204001c00100500640000041e000004000000000000000000000000000a000004120000000400012408000c00012410001400012407001c00020a006400f401640000040000000000000000000000000000000003060018001c000124`;\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n",
  "main.blocks": "<xml xmlns=\"https://developers.google.com/blockly/xml\"><variables><variable type=\"KIND_SpriteKind\" id=\"FYZr@.A$rvN+8LAu/_$h\">Player</variable><variable type=\"KIND_SpriteKind\" id=\":x9Q1i5{znaav46Y1~,x\">Projectile</variable><variable type=\"KIND_SpriteKind\" id=\"8?=r?1s$%!|AR+tf7xhO\">Food</variable><variable type=\"KIND_SpriteKind\" id=\"k;xtmP}{Hv8/XJ4JfmDy\">Enemy</variable><variable type=\"KIND_SpriteKind\" id=\"puO5l3FbJBWQ5r:v.SFZ\">Text</variable><variable type=\"KIND_SpriteKind\" id=\"rqrZnC|Ly643G5Xj;3Kh\">StatusBar</variable><variable type=\"KIND_SpriteKind\" id=\"1:,xBs$=yz,5EBRM;^{.\">Ball</variable><variable type=\"KIND_SpriteKind\" id=\"-wYv[`!q~SM,o+^P@sIF\">Booth</variable><variable type=\"KIND_SpriteKind\" id=\"!uwdEu29lQNP1EOAR;vi\">Mouse</variable><variable type=\"KIND_SpriteKind\" id=\"la/jdCwimN=V^:,%UZ0a\">Crosshair</variable><variable type=\"KIND_SpriteKind\" id=\"fL~@5nmZB#3Y()i{17,`\">Moon</variable><variable type=\"KIND_MultiplayerState\" id=\"4aX]Tag}almSu1Yh#8Y=\">score</variable><variable type=\"KIND_MultiplayerState\" id=\"nq=+2BtO@:,/Mrxd`(.|\">life</variable><variable id=\"T^uPUb:rM1`*KXuDUK3c\">locations</variable><variable id=\"JS!BfWA8,N#*@#}3vHAw\">proyectil</variable><variable id=\"sqUr3drqXd6o;h|zkI_$\">characters</variable><variable id=\"FVI~Q$-s??nIKC-CPr/|\">index</variable><variable id=\"vx~4_DS4tc2BE;Y^dEC.\">miSprite</variable><variable id=\"2$bvHnUD|Gf%IKIk|w(b\">myBall</variable><variable id=\"mKX7Jy~^SYAp6|Fxv{vl\">x-loc</variable><variable id=\"_dgCA+xg+vE.z_lmer$%\">y-loc</variable><variable id=\"C;y/-#PAqdSa80Uk-a}F\">list</variable><variable id=\"A-8gX8[k4p~V1+h$f@Ih\">number</variable></variables></xml>",
  "main.ts": "\n",
  "pxt.json": "{\n    \"name\": \"TMNT_Music\",\n    \"description\": \"\",\n    \"dependencies\": {\n        \"device\": \"*\"\n    },\n    \"files\": [\n        \"main.blocks\",\n        \"main.ts\",\n        \"assets.json\",\n        \"images.g.jres\",\n        \"images.g.ts\",\n        \"tilemap.g.jres\",\n        \"tilemap.g.ts\"\n    ],\n    \"targetVersions\": {\n        \"branch\": \"v1.12.30\",\n        \"tag\": \"v1.12.30\",\n        \"commits\": \"https://github.com/microsoft/pxt-arcade/commits/33228b1cc7e1bea3f728c26a6047bdef35fd2c09\",\n        \"target\": \"1.12.30\",\n        \"pxt\": \"8.5.41\"\n    },\n    \"preferredEditor\": \"tsprj\",\n    \"palette\": [\n        \"#000000\",\n        \"#FFFFFF\",\n        \"#FF2121\",\n        \"#DFDDDE\",\n        \"#FF8135\",\n        \"#FFF609\",\n        \"#8E2EC4\",\n        \"#408325\",\n        \"#003FAD\",\n        \"#87F2FF\",\n        \"#EBF8F9\",\n        \"#A4839F\",\n        \"#F9F6E1\",\n        \"#E5CDC4\",\n        \"#91463d\",\n        \"#000000\"\n    ]\n}\n",
  "tilemap.g.jres": "{\n    \"transparency16\": {\n        \"data\": \"hwQQABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true\n    },\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myTiles\"\n    }\n}",
  "tilemap.g.ts": "// Auto-generated code. Do not edit.\nnamespace myTiles {\n    //% fixedInstance jres blockIdentity=images._tile\n    export const transparency16 = image.ofBuffer(hex``);\n\n    helpers._registerFactory(\"tile\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"transparency16\":return transparency16;\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n"
}
```
