# ¡La comunicación lo es todo!

## Introducción @showdialog

¿Listo para ampliar tu aventura?

En este tutorial harás que parezca que envías
información a los satélites
cuando se pulsa el botón (A).

![Disparar proyectiles](/static/skillmap/galaxy/galaxy2.gif "¿Quieres mi información?")


## {2. Pruébalo}

**🚀 En el área de trabajo ya está el código de una nave voladora**

---

Juega con tu proyecto en la ventana del juego para comprobar que todo funciona como esperas.



## {3. Añade un evento de botón}

**¡Empezamos!**

¡Vamos a disparar proyectiles cuando se pulse el botón (A)!

~hint ¿Qué son los proyectiles?💡

---

En MakeCode Arcade, los proyectiles son sprites que se mueven solos,
a menudo en gran cantidad.

Los proyectiles tienen propiedades extra que los sprites normales no tienen.
Por ejemplo, se destruyen solos en cuanto salen de la pantalla, para que
la computadora no se sobrecargue.

hint~

- :game: Arrastra desde ``||controller:Controles||`` el bloque<br/>
``||controller:cuando botón [A] [presionado] ||``<br/>
a **una zona libre** del área de trabajo.


- :paint brush: Haz clic en el recuadro vacío y cambia a la **Galería** para
elegir la imagen **101**.


Ahora, cuando pulses el **botón (A)** (o la barra espaciadora),
tu nave enviará información hacia delante.



```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proyectil = sprites.createProjectileFromSprite(galaxyimgs.p101, myShip, 0, -150)
})
```



## {Paso 4}

**¡Pruébalo!**

- :binoculars: Haz clic en la pantalla del juego.

Pulsa el botón (A) o la barra espaciadora lo más rápido que puedas para que la información vuele por la galaxia.



## {5. Añade satélites}

**Añade los satélites**<br/>
🛰️ 🛰️ 🛰️

Vamos a añadir código que haga aparecer satélites cada pocos segundos.

---

- :circle: Arrastra desde ``||game: Juego||`` el bloque<br/>
``||game:actualizar juego cada [2000] ms||``<br/>
a **una zona libre** del área de trabajo.


- :paint brush: Haz clic en el recuadro vacío y cambia a la **Galería** para
elegir la imagen **Satellite**.


Ahora deberían caer satélites del cielo cada 2000 ms (2 segundos),
en una posición horizontal al azar.


```blocks
    namespace SpriteKind {
        export const Satellite = SpriteKind.create()
    }
game.onUpdateInterval(2000, function () {
    let mySat = sprites.createProjectileFromSide(galaxyimgs.Satellite, 0, 50)
    mySat.x = randint(5, 155)
    mySat.setKind(SpriteKind.Satellite)
})
```



## {6. Subir datos}

**Recibir información**

Añade el código que le dice a la computadora qué debe pasar cuando el proyectil de información toca el satélite.

---

- :paper plane: Arrastra desde ``||sprites:Objetos||`` el bloque<br/>
``||sprites:cuando el [sprite] de tipo [Proyectil] coincide con [otroSprite] de tipo [Satellite]||``<br/>
a **una zona libre** del área de trabajo.

Este bloque detecta cuando un **proyectil** de información **toca el satélite**.
Entonces destruye el proyectil (como si el satélite hubiera subido la información)
y suma **1** a tu puntaje.


```blocks
    namespace SpriteKind {
        export const Satellite = SpriteKind.create()
    }
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Satellite, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeScoreBy(1)
})
```



## {7. Muestra la subida}

**Subir y salir volando**

Cuando los proyectiles de información toquen los satélites,
los satélites deben mostrar la subida y después salir volando.

---

- :paper plane: Arrastra desde ``||sprites:Objetos||``<br/>
``||sprites:[otroSprite] decir ["Uploading..."]||``<br/>
**al final** del contenedor<br/>
``||sprites(noclick):cuando el [sprite] de tipo [Proyectil] coincide con [otroSprite] de tipo [Satellite]||``<br/>
que ya está en tu área de trabajo.


Así tu satélite mostrará el mensaje "Uploading..." cuando reciba tu información.

~hint ¿Por qué "otroSprite"? 💡

---

Quizá te hayas fijado en que los satélites reciben el nombre "mySat" al crearse,
pero en el evento de superposición los llamamos "otroSprite".

Esto es porque el nombre **mySat** lo comparten todos los satélites.
Si usas ese nombre, no sabes qué satélite recibirá la orden.

En nuestro programa queremos escribir código justo para los dos sprites
en los que un proyectil concreto toca un satélite concreto.
Por eso el evento de superposición nos da los apodos **sprite** y **otroSprite**.

Tal como hemos escrito nuestro código, **sprite** es justo el proyectil que necesitamos y
**otroSprite**
es justo el satélite que necesitamos.

hint~


```blocks
    namespace SpriteKind {
        export const Satellite = SpriteKind.create()
    }
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Satellite, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeScoreBy(1)
    otroSprite.sayText("Uploading...")
})
```



## {10. Salir volando}

Para que el satélite salga volando después de la subida, tienes que cambiar su velocidad.

---

- :paper plane: Arrastra desde ``||sprites:Objetos||``<br/>
``||sprites:ajustar la velocidad de [otroSprite] a vx [-30] vy [-30]||``<br/>
**al final** del contenedor<br/>
``||sprites(noclick):cuando el [sprite] de tipo [Proyectil] coincide con [otroSprite] de tipo [Satellite]||``<br/>
que ya está en tu área de trabajo.


Así tu satélite saldrá volando hacia arriba a la izquierda cuando
reciba tu información.



```blocks
    namespace SpriteKind {
        export const Satellite = SpriteKind.create()
    }
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Satellite, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeScoreBy(1)
    otroSprite.sayText("Uploading...")
    otroSprite.setVelocity(-30, -30)
})
```



## {Paso 11}

**¡Prueba tu juego!**

- :binoculars: Haz clic en la pantalla del juego.

Deberías poder enviar información a los satélites con el botón (A). Cuando un satélite
recibe información, debería decir "Uploading..." y salir volando, y tú ganas un punto.



## {Conseguido}

🎆 **¡Enhorabuena!** 🎆

¡Ahora puedes ganar puntos enviando información a los satélites!

~hint ¿Cómo puedo compartir mi proyecto?💡

---

**¿Quieres compartir tu proyecto?**

Haz clic en "Listo" para volver al mapa de habilidades. Abajo a la derecha encontrarás el botón de compartir.

![Comparte tu tarjeta](/static/skillmap/galaxy/share.gif )

hint~

Cuando estés listo, haz clic en **Listo** para volver al mapa de habilidades. ¡Allí
descubrirás cómo añadir asteroides a tu proyecto!


```blockconfig.global
    namespace SpriteKind {
        export const Satellite = SpriteKind.create()
    }

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    let proyectil = sprites.createProjectileFromSprite(img`
. 1 .
. 1 .
. 1 .
. . .
. 1 .
1 . 1
1 . 1
. 1 .
. . .
. 1 .
. 1 .
. 1 .
`, myShip, 0, -150)
})

game.onUpdateInterval(2000, function () {
    let mySat = sprites.createProjectileFromSide(img`.`, 0, 50)
    mySat.x = randint(5, 155)
    mySat.setKind(SpriteKind.Satellite)
})

sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Satellite, function (sprite, otroSprite) {
    sprite.destroy()
    info.changeScoreBy(1)
})
let otroSprite: Sprite = null
otroSprite.sayText("Uploading...")
otroSprite.setVelocity(-30, -30)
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
myShip = sprites.create(assets.image`Rocket`, SpriteKind.Player)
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

```


```template
    let myShip: Sprite = null
    scene.setBackgroundImage(galaxyimgs.Galaxy)
    scroller.scrollBackgroundWithSpeed(0, 10)
    myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
    controller.moveSprite(myShip, 100, 100)
    myShip.setStayInScreen(true)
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
