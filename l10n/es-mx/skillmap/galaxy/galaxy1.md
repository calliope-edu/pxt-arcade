# Prepara tu nave
### @explicitHints true

## Introducción @showdialog

Algunos satélites del programa espacial Azure han fallado de forma misteriosa
y necesitan una actualización. Para ayudar, tienes que estar en su línea de visión
directa, para poder enviarles los datos que los reparan.

Pero antes tienes que escribir el programa con el que ¡SALVARÁS LA GALAXIA!

![Volando por el espacio](/static/skillmap/galaxy/galaxy1.gif "A toda velocidad por el espacio")

<!--
---

Age: 12+<br/>
Exp: 🔴🔴⭕⭕⭕<br/>

---
-->


## {2. Prepara el escenario}
**Espacio en el espacio**
🌏 🪐 🌕

Elige un fondo para que tu proyecto quede bonito.

---

- :tree: Arrastra desde la categoría ``||scene:Escenario||``
``||scene:establecer imagen de fondo a [ ]||``<br/>
al contenedor vacío <br/>
``||loops(noclick):al inicio||``<br/>
que ya está en el área de trabajo.


- :paint brush: Haz clic en el recuadro vacío y cambia a la **Galería**
![Cambiar a la galería](/static/skillmap/assets/gallery.png "Cambia a la ventana de la galería")
para elegir el fondo **galaxy**. Después haz clic en **Listo**.
![Elige el fondo de galaxia](/static/skillmap/galaxy/galaxy-bg.png " ")



#### ~ tutorialhint

```blocks
// @highlight
scene.setBackgroundImage(galaxyimgs.Galaxy)
```




## {Paso 3}

**Mira tu proyecto**

- :binoculars: Echa un vistazo a la ventana del juego. <br/><br/>
¿Ves el fondo que has elegido?


![La ventana del juego está abajo a la derecha](/static/skillmap/assets/game-window.png "Haz clic en la ventana pequeña del juego para abrir la ventana grande.")





## {4. Hazlo volar}
**🌟 Movimiento 🌟**

---

- :arrows alternate:  Toma de ``||scroller:Scroller||`` el bloque <br/>
``||scroller:desplazar fondo con vx [-50] vy [-50]||`` <br/>
y colócalo **al final** del contenedor
``||loops(noclick):al inicio||``.


- :mouse pointer: Para que el fondo no se desplace hacia los lados, cambia **vx** a **0**.

- :mouse pointer: Para un ritmo bonito y lento hacia abajo, cambia **vy** a **10**.

~hint ¿Qué son vx y vy?💡

---

![VX y VY como direcciones en Arcade](/static/skillmap/galaxy/vxvy.png " ")

En MakeCode Arcade, **vx** significa "velocidad en dirección x", una forma
complicada de decir "lo rápido que algo se mueve a la izquierda o a la derecha".

- Cuanto mayor sea tu valor **vx**, más rápido se mueve algo hacia la derecha.
- Cuanto menor sea tu **vx**, más rápido se mueve hacia la izquierda.
- Si **vx** es 0, no se mueve nada hacia los lados.


Del mismo modo, **vy** significa "velocidad en dirección y", una forma
complicada de decir "lo rápido que algo se mueve hacia arriba o hacia abajo".

- Cuanto mayor sea tu valor **vy**, más rápido se mueve algo hacia abajo.
- Cuanto menor sea tu **vy**, más rápido se mueve hacia arriba.
- Si **vy** es 0, no se mueve ni hacia arriba ni hacia abajo.


hint~


#### ~ tutorialhint

```blocks
scene.setBackgroundImage(galaxyimgs.Galaxy)
// @highlight
scroller.scrollBackgroundWithSpeed(0, 10)
```


## {5. Elige tu nave}
**¡Escoge tu nave!**

---

- :paper plane: Arrastra desde ``||sprites:Objetos||``<br/>
``||variables(sprites):fijar [myShip] a objeto [ ] de tipo [Jugador]||``<br/>
**al final** del contenedor
``||loops:al inicio||``.


~hint ¿Qué es un sprite? 💡

---

En Arcade, cada personaje o imagen que hace algo se llama **SPRITE** (objeto).

Los sprites tienen propiedades que puedes usar y cambiar, por ejemplo el tamaño, la posición y el tiempo de vida.

Nuestra nave espacial también será un sprite.

hint~


- :paint brush: Haz clic en el recuadro vacío en el centro del bloque <br/>
 ``||variables(sprites):fijar [myShip] a objeto [ ] de tipo [Jugador]||``,<br/>
 cambia a la **Galería** y elige una nave espacial.
![Elige una nave](/static/skillmap/galaxy/bowie.png " ")



#### ~ tutorialhint

```blocks
scene.setBackgroundImage(galaxyimgs.Galaxy)
scroller.scrollBackgroundWithSpeed(0, 10)
// @highlight
let myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
```



## {6. Controla tu nave}

 **🚀 Hora de volar 🚀**

---

- :game: Arrastra desde ``||controller: Controles||``<br/>
``||controller:mover [myShip] con los botones||``<br/>
**al final** del contenedor
``||loops(noclick):al inicio||``.



#### ~ tutorialhint

```blocks
scene.setBackgroundImage(galaxyimgs.Galaxy)
scroller.scrollBackgroundWithSpeed(0, 10)
myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
// @highlight
controller.moveSprite(myShip)
```



## {Paso 7}

**¡Pruébalo!**

- :binoculars: Haz clic en la pantalla del juego.

Intenta mover tu nave con la cruceta,
las teclas de flecha o las teclas **W** y **S**.

¿Qué pasa si mantienes pulsada una tecla de flecha?



## {8. Quédate en la pantalla}

**¡Oh, no! ¡Si sales volando de la pantalla, tu nave desaparece!**

---

- :paper plane: Para que tu nave no salga por los bordes, ve a ``||sprites:Objetos||`` y arrastra<br/>
 ``||sprites:establecer [myShip] permanecer en pantalla <activado>||`` <br/>
 **al final** del contenedor ``||loops(noclick):al inicio||``.


#### ~ tutorialhint

```blocks
scene.setBackgroundImage(galaxyimgs.Galaxy)
scroller.scrollBackgroundWithSpeed(0, 10)
let myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
controller.moveSprite(myShip)
// @highlight
myShip.setStayInScreen(true)


```


## {9. Pruébalo}

**¡Muy bien hecho!**

---

- :binoculars: ¡Prueba tu proyecto otra vez!

Tu nave debería poder moverse a cualquier sitio sin salir de la pantalla.

¿Funciona todo como quieres hasta ahora?
Siempre puedes volver atrás y cambiar tu código si quieres que funcione de otra manera.



## {10. Conseguido}

** ☄️ ¡Éxito! ☄️**

¡Has completado tus primeros pasos!

~hint ¿Cómo puedo compartir mi proyecto?💡

---

**¿Quieres compartir tu proyecto?**

Haz clic en "Listo" para volver al mapa de habilidades. Abajo a la derecha encontrarás el botón de compartir.

![Comparte tu tarjeta](/static/skillmap/galaxy/share.gif )

hint~

Haz clic en **Listo** para volver al mapa de habilidades y sigue adelante para
descubrir cómo enviar información a través del espacio.


```blockconfig.global
let myShip = sprites.create(img`.`, SpriteKind.Player)
controller.moveSprite(myShip)
myShip.setStayInScreen(true)
```


```package
arcade-background-scroll=github:microsoft/arcade-background-scroll
galaxy-imgs=github:kiki-lee/galaxy-imgs#v0.0.9
```


```ghost
let miEnemigo: Sprite = null
let proyectil: Sprite = null
let barraEstado: StatusBarSprite = null
let myShip: Sprite = null
scene.setBackgroundImage(assets.image`Galaxy`)
scroller.scrollBackgroundWithSpeed(0, 10)
myShip = sprites.create(galaxyimgs.Rocket, SpriteKind.Player)
controller.moveSprite(myShip)
myShip.setStayInScreen(true)
myShip.y = 100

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
