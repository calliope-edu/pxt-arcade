# Gloria en llamas
### @explicitHints true


## Introducción a Gloria en llamas @showdialog

En este tutorial te enseñamos a crear un juego multijugador en el que tenéis que esquivar el fuego.

![Jugar a Gloria en llamas](/static/tutorials/blazing/blazing.gif " ")




## {2. Tu primer bloque}

**Elige tus personajes**

Ya hemos preparado en el área de trabajo un arreglo con personajes.

---

- :mouse pointer: Haz clic en cada personaje y cámbialo como más te guste.



#### ~ tutorialhint

```blocks
//@highlight
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
```



## {3. Los jugadores}

**Añade al jugador 1**

- :suitcase: Abre la categoría ``||bundles:Bundles||`` y arrastra el paquete <br/>
``||bundles:crear jugadores||``<br/>
**al final** del contenedor<br/>
``||loops(noclick):al iniciar||`` <br/>
que ya está en el área de trabajo.



#### ~ tutorialhint

```blocks
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
//@highlight
bundles.wrap1(function () {
    for (let index = 0; index <= 2; index++) {
        mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(playerImages[index], SpriteKind.Player))
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).x = 75 + -30 * index
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).ay = 600
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
    }
})
```


## {4. ¿Qué he hecho?}

**Lee aquí lo que hace cada bloque...**

Baja para llegar a la siguiente instrucción.

---

```block
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
```
Este bloque crea un arreglo con imágenes que usaremos para preparar a los jugadores.

---


```block
for (let index = 0; index <= 2; index++) { }
```
Esto es un `for loop` (bucle de conteo). Se repite tres veces y pone el valor de `index` en 0, 1 y 2. Lo usaremos para preparar a cada jugador.

---

```block
mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(playerImages[index], SpriteKind.Player))
```
En cada vuelta del bucle, el jugador correcto recibe la imagen que le toca del arreglo.

---

```block
mp.getPlayerSprite(mp.getPlayerByIndex(index)).x = 75 + -30 * index
```
Después de las tres vueltas del bucle, los tres jugadores están en su sitio en la pantalla (con un poco de matemáticas propias que usan el índice del `for loop`).

---

```block
mp.getPlayerSprite(mp.getPlayerByIndex(index)).ay = 600
```
Esto pone la aceleración vertical de cada sprite en 600, que funciona como la gravedad.

---

```block
mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
```
Así ningún sprite se cae de la pantalla cuando empieza a actuar la gravedad.




## {5. ¡Prueba tu juego!}


- :binoculars: Mira tu proyecto en la ventana de juego para ver qué ha hecho tu código.

Deberías ver tres sprites en fila.


~hint ¿Qué es un sprite? 💡

---

En Arcade, cada personaje o imagen que hace algo se llama **SPRITE**.

Los sprites tienen propiedades que puedes usar y cambiar, como el tamaño, la posición y la duración de vida.

Nuestros jugadores también serán sprites.

hint~




## {6. SALTAR}

**Haz que cada jugador salte cuando pulse el botón (A).**

- :game: Arrastra desde la categoría ``||mp:Multijugador||`` el paquete <br/>
``||mp:cuando botón [A] [presionado] para [jugador]||`` <br/>
a una zona **vacía** del área de trabajo. <br/>

Ahora, cuando un jugador pulse su botón (A), su sprite desafiará la gravedad durante un momento.



#### ~ tutorialhint

```blocks
//@highlight
mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player) {
    mp.getPlayerSprite(player).vy = -200
})
```



## {7. Añade proyectiles}

**¡Que vuele el fuego!**

- :circle: Abre la categoría ``||game:Juego||`` y arrastra el paquete<br/>
``||game:al actualizar el juego cada [900] ms||``<br/>
a una zona **vacía** del área de trabajo.


- :mouse pointer: Haz clic en el cuadrado gris vacío para elegir una imagen para el proyectil.
![Cambiar a Mis recursos](/static/skillmap/assets/my-assets-three.png " ")
Cambia a la biblioteca **Mis Activos** y elige la bola de fuego.



#### ~ tutorialhint

```blocks
//@highlight
game.onUpdateInterval(900, function () {
    let proyectil = sprites.createProjectileFromSide(assets.image`fireball`, -75, 0)
    proyectil.y = randint(0, 120)
})
```



## {8. Añade la línea de meta}

**Añade un punto final**

Necesitamos saber cuándo llegan los proyectiles al lado izquierdo de la pantalla para que los jugadores ganen un punto.

---

- :paper plane: Abre la categoría ``||sprites:Objetos||`` y arrastra el bloque<br/>
``||variables(sprites):fijar [finish] a objeto del tipo [Finish]||``
<br/>**al final** del contenedor<br/>
``||loops(noclick):al iniciar||`` <br/>
que ya está en el área de trabajo.


- :mouse pointer: Haz clic en el cuadro de imagen vacío y cambia a la biblioteca **Mis Activos**.<br/>
![Cambiar a Mis recursos](/static/skillmap/assets/my-assets-three.png " ")
Elige la línea negra alta llamada **finish**.



#### ~ tutorialhint

```blocks
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
bundles.wrap1(function () {
    for (let index = 0; index <= 2; index++) {
        mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(playerImages[index], SpriteKind.Player))
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).x = 75 + -30 * index
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).ay = 600
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
    }
})
//@highlight
let finish = sprites.create(assets.image`finish`, SpriteKind.Finish)

```




## {9. Mueve la línea de meta}

**Mueve la línea de meta a la izquierda.**

- :paper plane: Abre la categoría ``||sprites:Objetos||`` y arrastra<br/>
``||sprites:fijar [finish] [x] a [0]||``<br/>
**al final** del contenedor<br/>
``||loops(noclick):al iniciar||`` <br/>
que ya está en el área de trabajo.


#### ~ tutorialhint

```blocks
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
bundles.wrap1(function () {
    for (let index = 0; index <= 2; index++) {
        mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(playerImages[index], SpriteKind.Player))
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).x = 75 + -30 * index
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).ay = 600
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
    }
})
let finish = sprites.create(assets.image`finish`, SpriteKind.Finish)
//@highlight
    finish.x = 0
```



## {10. Echa un vistazo}


- :binoculars: Vuelve a mirar tu juego.

El primer jugador debería saltar cuando pulses el **botón (A)** o la barra espaciadora.

El **jugador 2** salta cuando pulsas la **tecla U** de tu teclado<br/>
(o haz clic en los iconos de multijugador para probar cada jugador con la barra espaciadora).

![Jugar con los botones del emulador](/static/tutorials/assets/multi.png " ")



## {11. Añade puntos}

**Da puntos cuando los proyectiles lleguen a la línea.**

- :users: Abre la categoría ``||sprites:Objetos||`` y arrastra el paquete<br/>
``||sprites:cuando [sprite] de tipo [Projectile] se superpone||``
<br/>a una zona **vacía** del área de trabajo.


Este evento da un punto cuando los proyectiles de bola de fuego tocan la línea de meta.


#### ~ tutorialhint

```blocks
//@highlight
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Finish, function (sprite, otroSprite) {
    info.changeScoreBy(1)
})
```




## {12. Añade vidas}

**Fija las vidas del grupo.**

- :id card: Abre la categoría ``||info:Información||`` y arrastra<br/>
``||info:fijar vidas a [5]||``<br/>
**al final** del contenedor<br/>
``||loops(noclick):al iniciar||`` <br/>
que ya está en el área de trabajo.


#### ~ tutorialhint

```blocks
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
bundles.wrap1(function () {
    for (let index = 0; index <= 2; index++) {
        mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(playerImages[index], SpriteKind.Player))
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).x = 75 + -30 * index
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).ay = 600
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
    }
})
let finish = sprites.create(assets.image`finish`, SpriteKind.Finish)
    finish.x = 0
    //@highlight
    info.setLife(5)
```




## {13. Quita vidas}

**Quita vidas cuando golpeen a los jugadores.**


- :paper plane: Abre la categoría ``||sprites:Objetos||`` y arrastra el paquete<br/>
``||sprites:cuando sprite de tipo [Projectile] se superpone ... [Player]||``<br/>
a una zona **vacía** del área de trabajo.

Así el grupo pierde una vida cuando un proyectil toca a un jugador.


```blockconfig.local
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Player, function (sprite, otroSprite) {
    sprites.destroy(sprite, effects.fire, 100)
    info.changeLifeBy(-1)
})
```


#### ~ tutorialhint

```blocks
//@highlight
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Player, function (sprite, otroSprite) {
    sprites.destroy(sprite, effects.fire, 100)
    info.changeLifeBy(-1)
})
```




## {14. ¡A jugar!}


- :binoculars: ¡Juega a tu juego!

Usa los iconos de multijugador para probar tu juego con cada jugador.

![Jugar con los botones del emulador](/static/tutorials/assets/multi.png " ")

Deberíais perder una vida cuando una bola de fuego golpee a alguien del equipo, pero ganar un punto cuando todos los jugadores la esquiven.




## {Final}

**🔥 ¡Muy bien hecho! 🔥**

¡Has terminado tu juego multijugador!

Cuando estés listo, inicia sesión y elige **Listo** para jugar en línea con tus amigos y ganar juntos.

**¿Conseguirá tu equipo 20 puntos antes de quedarse sin vidas?**






```blockconfig.global


let finish = sprites.create(img`.`, SpriteKind.Finish)
let proyectil = sprites.createProjectileFromSide(img`.`, -75, 0)

mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player) {
    mp.getPlayerSprite(player).vy = -200
})

bundles.wrap1(function () {
    for (let index = 0; index <= 2; index++) {
        let locations: tiles.Location[] = []
        mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(playerImages[index], SpriteKind.Player))
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).x = 75 + -30 * index
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).ay = 600
        mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
    }
})

sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Finish, function (sprite, otroSprite) {
    info.changeScoreBy(1)
})

game.onUpdateInterval(900, function () {
    proyectil = sprites.createProjectileFromSide(assets.image`fireball`, -75, 0)
    proyectil.y = randint(0, 120)
})
finish.x = 0
info.setLife(5)

```

```template
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
```



```ghost
namespace SpriteKind {
    export const Finish = SpriteKind.create()
}
mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player) {
    mp.getPlayerSprite(player).vy = -200
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Player, function (sprite, otroSprite) {
    sprites.destroy(sprite, effects.fire, 100)
    info.changeLifeBy(-1)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Finish, function (sprite, otroSprite) {
    info.changeScoreBy(1)
})
let proyectil: Sprite = null
let playerImages = [assets.image`red duck`, assets.image`blue duck`, assets.image`orange duck`]
for (let index = 0; index <= 2; index++) {
    let locations: tiles.Location[] = []
    mp.setPlayerSprite(mp.getPlayerByIndex(index), sprites.create(playerImages[index], SpriteKind.Player))
    tiles.placeOnTile(mp.getPlayerSprite(mp.getPlayerByIndex(index)), locations[index])
    mp.getPlayerSprite(mp.getPlayerByIndex(index)).x = 75 + -30 * index
    mp.getPlayerSprite(mp.getPlayerByIndex(index)).ay = 600
    mp.getPlayerSprite(mp.getPlayerByIndex(index)).setStayInScreen(true)
}
let finish = sprites.create(assets.image`finish`, SpriteKind.Finish)
finish.x = 0
info.setLife(5)
game.onUpdateInterval(900, function () {
    proyectil = sprites.createProjectileFromSide(assets.image`fireball`, -75, 0)
    proyectil.y = randint(0, 120)
})
game.onUpdateInterval(500, function () {
    if (Math.percentChance(33)) {
        mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).vy = -200
    } else if (Math.percentChance(33)) {
        mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.Two)).vy = -200
    } else {
        mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.Three)).vy = -200
    }
})


```


```package
multiplayer
```

```customts
namespace SpriteKind {
    //% isKind
    export const Finish = SpriteKind.create()
}

//% color=#6d5ba4 icon=""
namespace bundles{
    /**
    * this just holds code
    */
    //% block="crear jugadores"  weight=300
    //% handlerStatement=1
    //% help=tutorial-only
    export function wrap1(handler: () => void) {
        handler();
    }

    /**
    * this just holds code
    */
    //% block="crear línea de meta"  weight=300
    //% handlerStatement=1
    //% help=tutorial-only
    export function wrap2(handler: () => void) {
        handler();
    }

    /**
    * this just holds code
    */
    //% block="crear jugadores"  weight=300
    //% handlerStatement=1
    //% help=tutorial-only
    export function wrap3(handler: () => void) {
        handler();
    }

}

```

```assetjson
{
  "assets.json": "",
  "images.g.jres": "{\n    \"image2\": {\n        \"data\": \"hwQQABAAAAAAAAAAAAAAAAAAAEQkAgAAAABE1VUtIAAAQF3VVUUiAgBAVRVR1SICAEQdEdHdJCQAVBVRFVEtJABUFVERUUUkAFTVVRFRRSQA1N0RVVVNJABAXREV0S0kAEBdVR3RJAIAQFRVXVUkAgBARNRdRQAAAAAARCQCAAAAAAAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"displayName\": \"fireball\"\n    },\n    \"image3\": {\n        \"data\": \"hwQQABAAAAAAAAAAAMQMAAAAQARAM8QAAABAQzQzMwwAAEAiQzwzxAAARCQiwzPDAEAkQiLCM8MARCIiJEIzwwAkJCQyJDLDACRMLCIiIsNEJPJUIiIiwiIkUlUiIiLCRCRVVSIiIkIAQFVVIiIiRAAAXEUkIjIEAABQBEBERAAAAEAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"displayName\": \"red duck\"\n    },\n    \"image4\": {\n        \"data\": \"hwQQABAAAAAAAAAAAMsMAAAAsAuwiMsAAACwvYuIiAwAALBmuIyIywAAu2tmyIjIALBrtmbGiMgAu2Zma7aIyABra2vWa4bIAGu8bGZmZsi7a/ZLZmZmxmZr1kRmZmbGu2vdRGZmZrYAsEREZmZmuwAATLRrZtYLAABAC7C7uwAAALAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"displayName\": \"blue duck\"\n    },\n    \"p7I@x)wGtLkpOtwZ\": {\n        \"data\": \"hwQQABAAAAAAAAAAAMsMAAAAsAuw3csAAACwvdvd3QwAALBVvdzdywAAu1tVzd3NALBbtVXF3c0Au1VVW7XdzQBbW1vVW9XNAFu8XFVVVc27W/VLVVVVxVVb1URVVVXFu1vdRFVVVbUAsEREVVVVuwAATLRbVdULAABAC7C7uwAAALAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"displayName\": \"orange duck\"\n    },\n    \"image1\": {\n        \"data\": \"hwQCAHgAAAD///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////8=\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"displayName\": \"finish\"\n    },\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myImages\"\n    }\n}",
  "images.g.ts": "// Auto-generated code. Do not edit.\nnamespace myImages {\n\n    helpers._registerFactory(\"image\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"image2\":\n            case \"fireball\":return img`\n. . . . . . . . . . . . . . . . \n. . . . . . . . . . . . . . . . \n. . . . . 4 4 4 4 4 . . . . . . \n. . . 4 4 4 5 5 5 d 4 4 4 4 . . \n. . 4 d 5 d 5 5 5 d d d 4 4 . . \n. . 4 5 5 1 1 1 d d 5 5 5 4 . . \n. 4 5 5 5 1 1 1 5 1 1 5 5 4 4 . \n. 4 d d 1 1 5 5 5 1 1 5 5 d 4 . \n. 4 5 5 1 1 5 1 1 5 5 d d d 4 . \n. 2 5 5 5 d 1 1 1 5 1 1 5 5 2 . \n. 2 d 5 5 d 1 1 1 5 1 1 5 5 2 . \n. . 2 4 d d 5 5 5 5 d d 5 4 . . \n. . . 2 2 4 d 5 5 d d 4 4 . . . \n. . 2 2 2 2 2 4 4 4 2 2 2 . . . \n. . . 2 2 4 4 4 4 4 4 2 2 . . . \n. . . . . 2 2 2 2 2 2 . . . . . \n`;\n            case \"image3\":\n            case \"red duck\":return img`\n. . . . . . . . . 4 2 4 . . . . \n. . . . . . . . . 4 2 4 . . . . \n. . . . . . 4 4 4 4 4 4 . . . . \n. . . . . 4 4 2 2 2 2 2 4 . . . \n. . . . 4 4 2 4 c 2 2 5 5 c . . \n. 4 4 4 4 2 2 2 4 f 5 5 5 5 5 4 \n. 4 3 2 4 2 2 4 c 4 5 5 5 5 4 . \n. . 4 2 2 4 2 2 2 5 5 5 5 4 . . \n. . 4 3 2 2 4 2 2 2 2 2 2 4 . . \n. 4 3 4 2 2 2 3 2 2 2 2 2 2 4 . \n4 3 3 c 3 2 2 4 2 2 2 2 2 2 4 . \nc 3 3 3 c c 4 2 2 2 2 2 2 2 4 . \nc 4 3 3 3 3 3 2 2 2 2 2 2 2 4 . \n. c 3 3 3 3 3 3 2 2 2 2 2 3 4 . \n. . c 4 3 3 3 3 3 2 2 2 4 4 . . \n. . . c c c c c c c c 4 4 . . . \n`;\n            case \"image4\":\n            case \"blue duck\":return img`\n. . . . . . . . . b 6 b . . . . \n. . . . . . . . . b 6 b . . . . \n. . . . . . b b b b b b . . . . \n. . . . . b b 6 6 6 6 6 b . . . \n. . . . b b 6 b c 6 6 d 4 c . . \n. b b b b 6 6 6 b f d d 4 4 4 b \n. b d 6 b 6 6 b c b 4 4 4 4 b . \n. . b 6 6 b 6 6 6 4 4 4 4 b . . \n. . b 8 6 6 b 6 6 6 6 6 6 b . . \n. b 8 b 6 6 6 d 6 6 6 6 6 6 b . \nb 8 8 c 8 6 6 b 6 6 6 6 6 6 b . \nc 8 8 8 c c b 6 6 6 6 6 6 6 b . \nc b 8 8 8 8 8 6 6 6 6 6 6 6 b . \n. c 8 8 8 8 8 8 6 6 6 6 6 d b . \n. . c b 8 8 8 8 8 6 6 6 b b . . \n. . . c c c c c c c c b b . . . \n`;\n            case \"p7I@x)wGtLkpOtwZ\":\n            case \"orange duck\":return img`\n. . . . . . . . . b 5 b . . . . \n. . . . . . . . . b 5 b . . . . \n. . . . . . b b b b b b . . . . \n. . . . . b b 5 5 5 5 5 b . . . \n. . . . b b 5 b c 5 5 d 4 c . . \n. b b b b 5 5 5 b f d d 4 4 4 b \n. b d 5 b 5 5 b c b 4 4 4 4 b . \n. . b 5 5 b 5 5 5 4 4 4 4 b . . \n. . b d 5 5 b 5 5 5 5 5 5 b . . \n. b d b 5 5 5 d 5 5 5 5 5 5 b . \nb d d c d 5 5 b 5 5 5 5 5 5 b . \nc d d d c c b 5 5 5 5 5 5 5 b . \nc b d d d d d 5 5 5 5 5 5 5 b . \n. c d d d d d d 5 5 5 5 5 d b . \n. . c b d d d d d 5 5 5 b b . . \n. . . c c c c c c c c b b . . . \n`;\n            case \"image1\":\n            case \"finish\":return img`\nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \nf f \n`;\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"animation\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"song\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n",
  "main.blocks": "<xml xmlns=\"https://developers.google.com/blockly/xml\"><variables><variable id=\"dcuHOE)w3Dy2ga(*,{/+\">playerImages</variable><variable id=\"9XsA+9Yp~ML+3fS2UxPk\">index</variable><variable id=\"Iu0IA-Q`Z6{q;AY6Pq~N\">locations</variable><variable id=\"+1[X;7m[URg[C#$iB]W}\">finish</variable><variable id=\"~RqTMBwD|[OkKCrcz@$=\">proyectil</variable><variable id=\"RX5_{hl_iket8GKqRp_O\">miSprite</variable><variable type=\"KIND_SpriteKind\" id=\"##QU.N~3_~jV,Az:bFcd\">Player</variable><variable type=\"KIND_SpriteKind\" id=\"A84S$,NiW.X)*7t?i-(L\">Projectile</variable><variable type=\"KIND_SpriteKind\" id=\"`lZ-0^Tql%66mA(dw1)`\">Food</variable><variable type=\"KIND_SpriteKind\" id=\"=V6!#QIO]F:I#R`7|2*.\">Enemy</variable><variable type=\"KIND_SpriteKind\" id=\"swEIFl7XM8#;:QqasIzT\">Finish</variable></variables></xml>",
  "main.ts": "",
  "pxt.json": "{\n    \"name\": \"Blazing Glory - Assets\",\n    \"description\": \"\",\n    \"dependencies\": {\n        \"device\": \"*\"\n    },\n    \"files\": [\n        \"main.blocks\",\n        \"main.ts\",\n        \"assets.json\",\n        \"tilemap.g.jres\",\n        \"tilemap.g.ts\",\n        \"images.g.jres\",\n        \"images.g.ts\"\n    ],\n    \"targetVersions\": {\n        \"branch\": \"v1.12.24\",\n        \"tag\": \"v1.12.24\",\n        \"commits\": \"https://github.com/microsoft/pxt-arcade/commits/89b1551216675ebebbbe889528fa9279c1a7bef3\",\n        \"target\": \"1.12.24\",\n        \"pxt\": \"8.5.35\"\n    },\n    \"preferredEditor\": \"tsprj\"\n}\n",
  "tilemap.g.jres": "{\n    \"transparency18\": {\n        \"data\": \"hwQQABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true\n    },\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myTiles\"\n    }\n}",
  "tilemap.g.ts": "// Auto-generated code. Do not edit.\nnamespace myTiles {\n    //% fixedInstance jres blockIdentity=images._tile\n    export const transparency18 = image.ofBuffer(hex``);\n\n    helpers._registerFactory(\"tile\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"transparency18\":return transparency18;\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n"
}
```
