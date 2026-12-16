# Ahora se pone peligroso

## Introducción @showdialog

**¡Viajar por la galaxia puede ser peligroso!**

Vamos a añadir unos cuantos asteroides que tu nave tendrá que esquivar.

![Navegando](/static/skillmap/galaxy/galaxy3.gif "¡Fuera de mi camino!")


## {2. Lluvia de enemigos}

**¡Cuidado, asteroides!**<br/>
☄️ ☄️ ☄️

Vamos a añadir código que haga caer asteroides hacia la nave cada pocos segundos.

---

- :circle: Arrastra desde ``||game: Juego||`` el bloque<br/>
``||game:al actualizar el juego cada [3000] ms||``<br/>
a **una zona libre** del área de trabajo.


- :paint brush: Haz clic en el recuadro vacío y cambia a la **Galería** para
elegir la imagen **Asteroid**.


¿Ves lo parecido que es al código que creó nuestros satélites?


```blocks

game.onUpdateInterval(3000, function () {
    let myRock = sprites.createProjectileFromSide(galaxyimgs.Asteroid, 0, 90)
    myRock.x = randint(5, 155)
    myRock.setKind(SpriteKind.Enemy)
})
```


## {3. Choque}

**¡Colisión inminente!**

Añade código que le diga al ordenador qué debe pasar cuando el
asteroide (**Enemigo**) toca la nave (**Jugador**).

---

- :paper plane: Arrastra desde ``||sprites:Objetos||`` el bloque<br/>
``||sprites:cuando el [sprite] de tipo [Enemigo] se superpone [otroSprite] del tipo [Jugador]||``<br/>
a **una zona libre** del área de trabajo.

Este bloque detecta cuando un asteroide toca la nave del jugador.
Entonces destruye el asteroide y te quita una vida.


```blocks

sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeLifeBy(-1)
})
```



## {4. Temblor}

**Un poco de drama**

El juego queda mejor si le añades un poco de chispa.

---

- :tree: Arrastra desde ``||scene:Escenario||``<br/>
``||scene:sacudir la camera por [4] píxeles para [500] ms ||`` <br/>
**al principio** del bloque<br/>
``||sprites(noclick):cuando el [sprite] de tipo [Enemigo] se superpone [otroSprite] del tipo [Jugador]||``<br/>
que ya está en el área de trabajo.

Ahora tu nave temblará cuando un asteroide la golpee.


```blocks

sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    //@highlight
    scene.cameraShake(4, 500)
    sprite.destroy()
    info.changeLifeBy(-1)
})
```


## {5. Chispas}

**Añade chispas**

---

- :tree: Busca en el bloque<br/>
``||sprites(noclick):cuando el [sprite] de tipo [Enemigo] se superpone [otroSprite] del tipo [Jugador]||``<br/>
del área de trabajo y haz clic en el signo más (+) a la derecha del bloque <br/>
``||sprites(noclick):destruir [sprite] + ||``.

- :mouse pointer: Elige un efecto para tu asteroide. Por ejemplo, haz que se **desintegre** o que desaparezca en **fuego**.

- :mouse pointer: Cambia la duración del efecto a **100** para que sea bien cortito.


```blocks

sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    scene.cameraShake(4, 500)
    //@highlight
    sprite.destroy(effects.ashes, 100)
    info.changeLifeBy(-1)
})
```



## {6. Ganar}

**Tu misión**

La NASA te necesita: ¡actualiza 20 satélites para ganar!

---

- :id card: Arrastra desde ``||info:Información||`` el bloque<br/>
``||info:en puntaje [20]||``<br/>
a **una zona libre** del área de trabajo.

¡Ahora ganarás el juego si tu puntuación llega a 20 antes de quedarte sin vidas!


```blocks
info.onScore(20, function () {
    game.gameOver(true)
})
```


## {7. Anima}

**Anima el juego**

Puedes animar cualquiera de tus sprites
arrastrando un bloque de ``||animation:Animación||``
al final del evento en el que se crea.

---

- :chevron up: Haz clic en **Avanzado** para ver el menú ``||animation:Animación||``.

- :sync: Coloca desde ``||animation:Animación||`` el bloque<br/>
``||animation:animar [myShip]||``<br/>
**al final** del contenedor ``||loops(noclick):al iniciar||`` que ya está en el área de trabajo.

- :mouse pointer: Haz clic en el recuadro vacío para elegir tu nave animada.


```blocks
    let myShip: Sprite = null
    scene.setBackgroundImage(galaxyimgs.Galaxy)
    scroller.scrollBackgroundWithSpeed(0, 10)
    myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
    controller.moveSprite(myShip, 100, 100)
    myShip.setStayInScreen(true)
    //@highlight
    animation.runImageAnimation(
        myShip,
        [img`
    .......99.......
    ......9119......
    .....911119.....
    .....116a11.....
    .....16cca1.....
    .....11cc11.....
    ....11111111....
    ....961111a9....
    ...96f1111fa9...
    ...9ff1111ff9...
    ..96ff1111ffa9..
    ..9fff1111fff9..
    .96fff1111fffa9.
    .96f.ffffff.fa9.
    .d....aaaa....9.
    ......4554......
    .....4.44.4.....
    ....4.5455.4....
    ........4.......
    ................
    ................
    ................
    `],
        100,
        true
    )
```





## {Paso 8}

**¡Prueba tu juego!**

- :binoculars: Haz clic en la pantalla del juego.

Debería salir fuego de tus motores, y tu nave debería temblar cuando un asteroide la golpee.




## {9. Aún más animación}

¿Sabrías animar también tus satélites y asteroides?

---

- :sync: Coloca desde ``||animation:Animación||`` el bloque<br/>
``||animation:animar [myShip]||``<br/>
**al final** del contenedor ``||game(noclick):al actualizar el juego||``
en el que se crea tu sprite.

- :mouse pointer: Cambia ``||variables(noclick):myShip||`` por el nombre del sprite que
quieres animar y luego haz clic en el recuadro vacío para **elegir tu animación**.


```blocks
game.onUpdateInterval(3000, function () {
    let myRock = sprites.createProjectileFromSide(galaxyimgs.Asteroid, 0, 90)
    myRock.x = randint(5, 155)
    myRock.setKind(SpriteKind.Enemy)
    //@highlight
    animation.runImageAnimation(
        myRock,
        [img`
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . c c c . . . . . .
    . . . . . . a b a a . . . . . .
    . . . . . c b a f c a c . . . .
    . . . . c b b b f f a c c . . .
    . . . . b b f a b b a a c . . .
    . . . . c b f f b a f c a . . .
    . . . . . c a a c b b a . . . .
    . . . . . . c c c c . . . . . .
    . . . . . . . c . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    `],
        100,
        true
    )
```



## {Paso 10}

**¡Lo has conseguido!**

- :binoculars: Haz clic en la pantalla del juego para probar tu juego terminado.

¿Ves tus animaciones?

¡Intenta actualizar los 20 satélites antes de quedarte sin vidas!





## {13. Conseguido}

**¡Enhorabuena!**

---

¡Has escrito el código con el que **salvas la galaxia**!

~hint ¿Cómo puedo compartir mi proyecto?💡

---

**¿Quieres compartir tu proyecto?**

Haz clic en "Listo" para volver al mapa de habilidades. Abajo a la derecha encontrarás el botón de compartir.

![Comparte tu tarjeta](/static/skillmap/galaxy/share.gif )

hint~


Cuando estés listo, haz clic en **Listo** para volver al mapa de habilidades.
¡Allí podrás compartir tu juego o seguir cambiándolo con la caja de herramientas completa!



```blockconfig.global
game.onUpdateInterval(3000, function () {
    let myRock = sprites.createProjectileFromSide(img`
        . . . .
        . . . .
        . . . .
        . . . .
        `, 0, 90)
    myRock.x = randint(5, 155)
    myRock.setKind(SpriteKind.Enemy)
})

sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeLifeBy(-1)
})

    scene.cameraShake(4, 500)

info.onScore(20, function () {
    game.gameOver(true)
})

animation.runImageAnimation(
myShip,
[img`.`],
100,
true
)

```



```package
arcade-background-scroll=github:microsoft/arcade-background-scroll
galaxy-imgs=github:kiki-lee/galaxy-imgs#v0.0.9
```



```ghost

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proyectil = sprites.createProjectileFromSprite(assets.image`Dart1`, myShip, 0, -150)
    proyectil.startEffect(effects.fire)
})

let proyectil: Sprite = null
let barraEstado: StatusBarSprite = null
let myShip: Sprite = null
scene.setBackgroundImage(assets.image`Galaxy`)
scroller.scrollBackgroundWithSpeed(0, 10)
myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
controller.moveSprite(myShip, 100, 100)
myShip.setStayInScreen(true)

game.onUpdateInterval(2000, function () {
    mySat = sprites.createProjectileFromSide(assets.image`Satellite`, 0, 50)
    mySat.x = randint(5, 155)
})

myShip.y = 100

sprites.onOverlap(SpriteKind.Satellite, SpriteKind.Projectile, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeScoreBy(1)
    otroSprite.sayText("Uploading...")
    otroSprite.setVelocity(-30, -30)
})

    scene.cameraShake(4, 500)

    animation.runImageAnimation(
miSprite,
assets.animation`BowieAnimated`,
100,
true
)
```


```template
    let myShip: Sprite = null
    scene.setBackgroundImage(galaxyimgs.Galaxy)
    scroller.scrollBackgroundWithSpeed(0, 10)
    myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
    controller.moveSprite(myShip, 100, 100)
    myShip.setStayInScreen(true)


sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Satellite, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeScoreBy(1)
    otroSprite.sayText("Uploading...")
    otroSprite.setVelocity(-30, -30)
})

game.onUpdateInterval(2000, function () {
    let mySat = sprites.createProjectileFromSide(galaxyimgs.Satellite, 0, 50)
    mySat.x = randint(5, 155)
    mySat.setKind(SpriteKind.Satellite)
})

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proyectil = sprites.createProjectileFromSprite(galaxyimgs.p101, myShip, 0, -150)
})

```


```customts
    namespace SpriteKind {
      //% isKind
        export const Satellite = SpriteKind.create()
    }
```


```simtheme
{
    "palette": [
        "#000000",
        "#FFFFFF",
        "#FF92BA",
        "#993648",
        "#FF8135",
        "#FFF76B",
        "#0BA6B1",
        "#FFB5AF",
        "#003FAD",
        "#87F2FF",
        "#8E2EC4",
        "#A4839F",
        "#5C406c",
        "#C0C0C0",
        "#180A42",
        "#001E57"
    ]
}
```
