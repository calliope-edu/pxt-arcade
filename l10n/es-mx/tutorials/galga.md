# Galga

### ~button /#tutorial:/tutorials/galga

¡Prueba este tutorial!

### ~

### @autoexpandOff true

## {Introducción @unplugged}

**En este tutorial vas a crear un avión espacial
que puede abrirse paso entre naves enemigas.**

¿Podrás sobrevivir al ataque sin fin?

![Avión espacial y naves atacantes](/static/tutorials/galga.gif)

## {Paso 1}

✈️ Primero necesitamos un **avión espacial** como [__*sprite*__](#sprite "imagen 2D que se mueve por la pantalla") ✈️

---

► Toma de la categoría ``||sprites:Objetos||`` un bloque
``||variables(sprites):fijar [miSprite] a objeto [ ] de tipo [Jugador]||`` y
ponlo dentro del bloque **al iniciar** que ya está en el área de trabajo.

► En el nuevo bloque, haz clic en la palabra ``||variables(noclick):[miSprite]||`` para
cambiar el nombre de la variable a ``||variables(noclick):[spacePlane]||``.

► Ahora haz clic en el cuadro gris del nuevo bloque para abrir el editor de imágenes.
Dibuja un avión o elige algo de la galería.


```blocks
let spacePlane = sprites.create(img`
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 8 2 . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 1 1 1 . . . . . 9 9 9 9 9 . . . . . . . . . . . . . . .
    . . . . 2 2 2 2 . . . 9 9 9 9 9 9 9 . . . . . . . . . . . . . .
    . 4 4 4 f 8 6 6 6 6 6 6 9 9 9 9 9 6 6 6 . . . . . . . . . . . .
    4 4 4 f 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . . .
    . 4 4 f 6 8 8 8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . .
    . . 4 4 f 8 8 . . . . . 8 8 8 8 6 6 6 6 6 6 6 . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 8 2 . . . . . . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . .
    . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
`, SpriteKind.Player)
```

## {Controla tu nave}

**¡Qué avión tan genial! ¡Ahora vamos a ponerlo en movimiento!**

---

► Busca el bloque ``||controller:mover [miSprite] con los botones ⊕||``
y arrástralo abajo del todo dentro del contenedor ``||loops:al inicio||``.

► Cambia **miSprite** por **spacePlane**.

► Haz clic en el ⊕ de la derecha del nuevo bloque para poder cambiar
la velocidad de **vx** y **vy** a **200**.

---

Ahora tu nave se mueve con el joystick o con las teclas **W A S D**.
¡Prueba a volar con tu nave en el simulador!
<br/>

```blocks
let spacePlane = sprites.create(img`
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 8 2 . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 1 1 1 . . . . . 9 9 9 9 9 . . . . . . . . . . . . . . .
    . . . . 2 2 2 2 . . . 9 9 9 9 9 9 9 . . . . . . . . . . . . . .
    . 4 4 4 f 8 6 6 6 6 6 6 9 9 9 9 9 6 6 6 . . . . . . . . . . . .
    4 4 4 f 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . . .
    . 4 4 f 6 8 8 8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . .
    . . 4 4 f 8 8 . . . . . 8 8 8 8 6 6 6 6 6 6 6 . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 8 2 . . . . . . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . .
    . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
`, SpriteKind.Player)
// @highlight
controller.moveSprite(spacePlane, 200, 200)
```

## {Quédate en la pantalla}

**¡Oh, no! ¡Si sales volando de la pantalla, tu avión desaparece!**

---

► Para que tu nave no vuele más allá de los bordes, busca
 el bloque ``||sprites:fijar [miSprite] [permanecer en pantalla] <ACTIVADO>||`` y
ponlo al final del programa.

► Cambia **miSprite** por **spacePlane**.

```blocks
let spacePlane = sprites.create(img`
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 8 2 . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 1 1 1 . . . . . 9 9 9 9 9 . . . . . . . . . . . . . . .
    . . . . 2 2 2 2 . . . 9 9 9 9 9 9 9 . . . . . . . . . . . . . .
    . 4 4 4 f 8 6 6 6 6 6 6 9 9 9 9 9 6 6 6 . . . . . . . . . . . .
    4 4 4 f 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . . .
    . 4 4 f 6 8 8 8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . .
    . . 4 4 f 8 8 . . . . . 8 8 8 8 6 6 6 6 6 6 6 . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 8 2 . . . . . . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . .
    . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
`, SpriteKind.Player)
controller.moveSprite(spacePlane, 200, 200)
// @highlight
spacePlane.setStayInScreen(true)
```

## {Paso 4}

Normalmente tu jugador tiene dos vidas.
Vamos a cambiarlo a tres.

---

► Pon un bloque ``||info:fijar vidas en [3]||`` en el
contenedor **al iniciar**.


```blocks
let spacePlane = sprites.create(img`
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 8 2 . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . 1 1 1 . . . . . 9 9 9 9 9 . . . . . . . . . . . . . . .
    . . . . 2 2 2 2 . . . 9 9 9 9 9 9 9 . . . . . . . . . . . . . .
    . 4 4 4 f 8 6 6 6 6 6 6 9 9 9 9 9 6 6 6 . . . . . . . . . . . .
    4 4 4 f 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . . .
    . 4 4 f 6 8 8 8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . . . . . . . .
    . . 4 4 f 8 8 . . . . . 8 8 8 8 6 6 6 6 6 6 6 . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 8 2 . . . . . . . . . . . . . .
    . . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . .
    . . . . . . . . . . 8 8 8 8 8 2 . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
`, SpriteKind.Player)
controller.moveSprite(spacePlane, 200, 200)
spacePlane.setStayInScreen(true)
// @highlight
info.setLife(3)
```

## {Paso 5}

**Para protegernos, queremos disparar proyectiles
a los enemigos que se acercan pulsando un botón.**

---

► Arrastra un contenedor ``||controller:cuando botón [A] [presionado]||`` a una zona
vacía del área de trabajo.

► Pon un bloque
``||variables(sprites):fijar [proyectil] a proyectil [ ] desde [miSprite] con vx [50] vy [50]||``
dentro del nuevo contenedor y haz clic en el cuadro gris para dibujar tu flecha.

► Cambia **miSprite** por **spacePlane**. Cambia **vx** a **[200]** y **vy** a **[0]**.


```blocks
let spacePlane: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    let proyectil = sprites.createProjectileFromSprite(img`
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . 5 a a 2 . . . . . . . . .
        . . 5 5 a 2 2 2 2 4 4 4 . . . .
        . . . 5 a a 2 . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
    `, spacePlane, 200, 0)
})
```

## {Paso 6 }

**De vez en cuando, un enemigo debe venir volando hacia nosotros.**

Vamos a añadir código que se encargue de ello.

---

► Pon un contenedor ``||game:actualizar juego cada [500] ms||`` en
una zona vacía del área de trabajo y cambia **500** por **1000**.

► Pon dentro un bloque
``||variables(sprites):fijar [miSprite] a objeto [ ] de tipo [Jugador]||`` y
cambia el **tipo** de **Jugador** a **Enemigo**.

► En el nuevo bloque, haz clic en ``||variables(noclick):miSprite||`` para
cambiar el nombre de la variable a ``||variables(noclick):bogey||``.

► Haz clic en el cuadro gris para dibujar tu nave enemiga.

```blocks
game.onUpdateInterval(1000, function () {
    let bogey = sprites.create(img`
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . 9 9 . . . . . 5 . . . .
        . . . 9 9 9 9 . . . 5 5 . . . .
        2 2 2 2 9 9 2 2 2 2 2 f 4 4 . .
        . . 2 2 2 2 5 5 5 2 2 f 4 4 4 .
        . . . . . . 5 5 5 . . . . . . .
        . . . . . . . 5 5 . . . . . . .
        . . . . . . . . 5 . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
    `, SpriteKind.Enemy)
})
```

## {Paso 7}

**El enemigo debe volar de derecha a izquierda.**

---

► Toma un bloque ``||sprites:ajustar la velocidad de [miSprite] a vx [50] vy [50]||`` y ponlo
al final de tu contenedor **al actualizar el juego**.

► Cambia **miSprite** por **bogey**.

► Cambia la velocidad horizontal (**vx**) a **-100**
para que vaya a toda prisa hacia el borde izquierdo de la pantalla, y cambia la
velocidad vertical (**vy**) a **0** para que el avión no
se desvíe hacia arriba ni hacia abajo.

```blocks
game.onUpdateInterval(1000, function () {
    let bogey = sprites.create(img`
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . 9 9 . . . . . 5 . . . .
        . . . 9 9 9 9 . . . 5 5 . . . .
        2 2 2 2 9 9 2 2 2 2 2 f 4 4 . .
        . . 2 2 2 2 5 5 5 2 2 f 4 4 4 .
        . . . . . . 5 5 5 . . . . . . .
        . . . . . . . 5 5 . . . . . . .
        . . . . . . . . 5 . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
    `, SpriteKind.Enemy)
    // @highlight
    bogey.setVelocity(-100, 0)
})
```

## {Paso 8}

**¿Cómo vas a ganar si los enemigos** [__*aparecen*__](#spawnd "surgen de repente") **justo encima de ti?**

---

► Toma un bloque ``||sprites:establecer [miSprite] en la posición x [0] y [0]||``
y ponlo al final de tu bloque **al actualizar el juego**. Cambia **miSprite**
por **bogey**.

► Cambia el valor de **x** a **160** para que el enemigo empiece justo en el borde
derecho de la pantalla, y usa un bloque ``||math:elegir al azar entre [0] y [10]||`` para
sustituir el valor de **y**, así los enemigos llegarán cada vez desde una altura distinta.

► Cambia tu bloque aleatorio a **5** hasta **115** para aprovechar la mayor parte de la
altura de la pantalla sin salirte de la zona de juego.



```blocks
game.onUpdateInterval(1000, function () {
    let bogey = sprites.create(img`
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . 9 9 . . . . . 5 . . . .
        . . . 9 9 9 9 . . . 5 5 . . . .
        2 2 2 2 9 9 2 2 2 2 2 f 4 4 . .
        . . 2 2 2 2 5 5 5 2 2 f 4 4 4 .
        . . . . . . 5 5 5 . . . . . . .
        . . . . . . . 5 5 . . . . . . .
        . . . . . . . . 5 . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
    `, SpriteKind.Enemy)
    bogey.setVelocity(-100, 0)
    // @highlight
  bogey.setPosition(160, randint(5, 115))
})
```

## {Paso 9}

Para que todo quede ordenado, tenemos que destruir los enemigos que pasan
de largo y salen de la pantalla.

---

► Pon un bloque ``||sprites:fijar miSprite [autodestruir] <DESACTIVADO>||`` al
final del contenedor **al actualizar el juego** y cambia **`<DESACTIVADO>`** a **`<ACTIVADO>`**.

► Cambia **miSprite** por **bogey**.

```blocks
game.onUpdateInterval(1000, function () {
    let bogey = sprites.create(img`
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . 9 9 . . . . . 5 . . . .
        . . . 9 9 9 9 . . . 5 5 . . . .
        2 2 2 2 9 9 2 2 2 2 2 f 4 4 . .
        . . 2 2 2 2 5 5 5 2 2 f 4 4 4 .
        . . . . . . 5 5 5 . . . . . . .
        . . . . . . . 5 5 . . . . . . .
        . . . . . . . . 5 . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
    `, SpriteKind.Enemy)
    bogey.setVelocity(-100, 0)
    bogey.setPosition(160, randint(5, 115))
    // @highlight
    bogey.setFlag(SpriteFlag.AutoDestroy, true)
})
```

## {Paso 10}

**No pasa nada cuando tu flecha golpea a un enemigo...**
Vamos a cambiarlo.

---

► Pon un contenedor ``||sprites:cuando [sprite] de tipo [Jugador] coincide con [otroSprite] de tipo [Jugador]||``
en una zona vacía del área de trabajo.

► Cambia el primer tipo de sprite de **Jugador** a **Proyectil** y el
tipo de **otroSprite** de **Jugador** a **Enemigo**.


```blocks
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function (sprite, otroSprite) {
})
```

## {Paso 11}

Ahora añade los bloques que destruyen el otro sprite.

---

► Pon un bloque ``||sprites:destruir [miSprite]||`` en el contenedor
vacío **cuando sprite se superpone**.

► Arrastra el valor ``||variables(noclick):otroSprite||`` desde
la cabecera del contenedor **cuando sprite se superpone** y ponlo en lugar de
**miSprite** en el bloque **destruir**.

► Haz clic en el **⊕** de la derecha del bloque **destruir** y elige el
efecto **fire** para darle más chispa.

```blocks
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function (sprite, otroSprite) {
    // @highlight
    otroSprite.destroy(effects.fire, 500)
})
```


## {Paso 12}

**¡IMPACTO!**

Por cada enemigo alcanzado, el jugador debería ganar **1** punto.

---

► Pon un bloque ``||info:cambiar puntaje por [1]||`` al final del
contenedor **cuando sprite se superpone**.

```blocks
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function (sprite, otroSprite) {
    otroSprite.destroy(effects.fire, 500)
    // @highlight
    info.changeScoreBy(1)
})
```

## {Paso 13}

**¿Y si el enemigo nos golpea?**

Necesitamos código que le diga al programa qué tiene que pasar cuando el sprite enemigo
se superpone con el jugador.

---

► Pon un nuevo contenedor ``||sprites:cuando [sprite] de tipo [Jugador] coincide con [otroSprite] de tipo [Jugador]||``
en una zona vacía del área de trabajo.

► Cambia el tipo de **otroSprite** de **Jugador** a **Enemigo**.


```blocks
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite, otroSprite) {
})
```

## {Paso 14}

Cuando nos golpeen, la cámara debe temblar, el enemigo debe explotar
y nuestro marcador debe perder una vida.

---

► Pon un bloque ``||sprites:destruir [miSprite]||`` en el contenedor
vacío **cuando sprite Jugador se superpone Enemigo** y cambia **miSprite** por **otroSprite**.

► Pon un bloque ``||scene:sacudir la camera por [4] píxeles para [500] ms||`` al
final del contenedor **cuando sprite Jugador se superpone Enemigo**.

► Pon un bloque ``||info:cambiar vidas por [-1]||`` al
final del contenedor **cuando sprite Jugador se superpone Enemigo**.


```blocks
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite, otroSprite) {
    otroSprite.destroy()
    scene.cameraShake(4, 500)
    info.changeLifeBy(-1)
})
```

## {Final @fullscreen}

🎆 **¡Enhorabuena!** 🎆

¡Has terminado tu juego!

Ahora puedes manejar tu avión espacial con las teclas de dirección y
disparar flechas con el botón **Ⓐ**.

![Avión espacial y naves atacantes](/static/tutorials/galga.gif)
