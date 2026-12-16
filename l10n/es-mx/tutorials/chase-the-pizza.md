# Atrapa la pizza
### @explicitHints true


### ~button /#tutorial:/tutorials/chase-the-pizza

¡Prueba este tutorial!

### ~

## Introducción @showdialog

![Animación del juego](/static/tutorials/chase-the-pizza/chasing.gif)

¡Crea un juego en el que tengas que comerte toda la pizza que puedas
antes de que se acabe el tiempo!


## {Paso 2}

**Pon el color de fondo**

---

- :tree: Abre la categoría <br/>
``||scene:Escenario||``<br/>
en la caja de herramientas y arrastra <br/>
``||scene:establecer color de fondo a [ ]||`` <br/>
al contenedor **vacío** ``||loops(noclick):al inicio||`` que ya está en tu área de trabajo.

~hint ¿Qué significa esto? 🤷🏽

---

En las instrucciones resaltamos algunos textos para que veas mejor qué tienes que buscar.

Por ejemplo, cuando te sugerimos el bloque <br/>
``||scene:establecer color de fondo a [ ]||``<br/>
nos referimos a este bloque: <br/>

```block
scene.setBackgroundColor(13)
```

hint~

💡 _Puedes elegir tu propio color si no te gusta el del bloque._


---

- :mouse pointer: Haz clic en el botón **Siguiente** para pasar al
siguiente paso del tutorial.


#### ~ tutorialhint
```blocks
// @highlight
scene.setBackgroundColor(13)
```


## {Paso 3}

Añade un **sprite** para el jugador.

---

- :paper plane: Abre la categoría ``||sprites:Objetos||`` y arrastra <br/>
``||variables(sprites):fijar [miSprite] a objeto [ ] de tipo [Jugador]||`` <br/>
**al final** del bloque ``||loops(noclick):al inicio||`` que ya está en tu área de trabajo.

---


~hint ¿Qué es un sprite? 💡

---

En Arcade, cada personaje o imagen que hace algo se llama **SPRITE**.

Los sprites tienen propiedades que puedes usar y cambiar,
como el tamaño, la posición y la duración de vida.

Nuestro jugador también es un sprite.

hint~


~hint Enséñamelo 🔍

![Añadir un bloque de sprite](/static/tutorials/chase-the-pizza/mySprite.gif)

hint~


#### ~ tutorialhint
```blocks
let miSprite: Sprite = null
scene.setBackgroundColor(13)
// @highlight
miSprite = sprites.create(img`.`, SpriteKind.Player)
```

## {Paso 4}

- :mouse pointer: Dibuja tu sprite: haz clic en el cuadrado gris vacío del bloque <br/>
``||variables(sprites):fijar [miSprite] a objeto [ ] de tipo [Jugador]||`` <br/>
para abrir el **editor de sprites**.


- :mouse pointer: Haz clic en **Listo** cuando termines de dibujar.

~hint Enséñamelo 🔍

![Editor de imágenes](/static/tutorials/chase-the-pizza/draw.gif)

hint~



#### ~ tutorialhint
```blocks
let miSprite: Sprite = null
scene.setBackgroundColor(13)
// @highlight
miSprite = sprites.create(img`
. . . . . 5 5 5 5 5 5 5 . . . . 
. . . 5 5 5 5 5 5 5 5 5 5 5 . . 
. . 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. . 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. 5 5 5 5 f 5 5 5 5 f 5 5 5 5 5 
. 5 5 5 5 f f 5 5 5 f f 5 5 5 5 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 f f f f f f f f f 5 5 5 
. 5 5 5 5 f b b b b b f 5 5 5 5 
. . 5 5 5 5 f b b b f 5 5 5 5 . 
. . 5 5 5 5 5 f f f 5 5 5 5 5 . 
. . . 5 5 5 5 5 5 5 5 5 5 5 . . 
. . . . . 5 5 5 5 5 5 5 . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```


## {Paso 5}

**Pon el sprite en movimiento**

---

- :game: Abre ``||controller:Controles||`` y arrastra<br/>
``||controller:mover [miSprite] con los botones||``<br/>
**al final** del bloque <br/>
``||loops(noclick):al inicio||`` que ya está en tu área de trabajo.

Ahora puedes mover tu sprite por la pantalla con las flechas de la cruceta o de tu teclado.


~hint Enséñamelo 🔍

![Añadir el bloque de movimiento](/static/tutorials/chase-the-pizza/move.gif)

hint~


#### ~ tutorialhint
```blocks
let miSprite: Sprite = null
scene.setBackgroundColor(13)
miSprite = sprites.create(img`
. . . . . 5 5 5 5 5 5 5 . . . . 
. . . 5 5 5 5 5 5 5 5 5 5 5 . . 
. . 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. . 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. 5 5 5 5 f 5 5 5 5 f 5 5 5 5 5 
. 5 5 5 5 f f 5 5 5 f f 5 5 5 5 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 f f f f f f f f f 5 5 5 
. 5 5 5 5 f b b b b b f 5 5 5 5 
. . 5 5 5 5 f b b b f 5 5 5 5 . 
. . 5 5 5 5 5 f f f 5 5 5 5 5 . 
. . . 5 5 5 5 5 5 5 5 5 5 5 . . 
. . . . . 5 5 5 5 5 5 5 . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
// @highlight
controller.moveSprite(miSprite)
```




## {Paso 6}


- :binoculars: ¡Prueba tu proyecto en la ventana de juego!

Deberías poder mover tu sprite con la cruceta o con las teclas de flecha de tu teclado.


![Busca la ventana de juego abajo a la derecha](/static/tutorials/chase-the-pizza/game.png)







## {Paso 7}

**Añade una pizza**

---

- :paper plane: Abre ``||sprites:Objetos||`` y arrastra<br/>
``||variables(sprites):fijar [pizza] a objeto [ ] de tipo [Jugador]||``<br/>
**al final** del bloque <br/>
``||loops(noclick):al inicio||`` que ya está en tu área de trabajo.


- :mouse pointer: Haz clic en **Jugador** en<br/>
``||variables(noclick):fijar [pizza] a objeto [ ] de tipo [Jugador]||``<br/>
y elige **Comida** en su lugar.

---

~hint Enséñamelo 🔍

![Cambiar la pizza a Comida](/static/tutorials/chase-the-pizza/food.gif)

hint~


```blockconfig.local
let pizza = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```


#### ~ tutorialhint
```blocks
let miSprite: Sprite = null
let pizza: Sprite = null
scene.setBackgroundColor(13)
miSprite = sprites.create(img`
. . . . 5 5 5 5 5 5 5 . . . . . 
. . 5 5 5 5 5 5 5 5 5 5 5 . . . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 . . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 . . 
5 5 5 5 f 5 5 5 5 f 5 5 5 5 5 . 
5 5 5 5 f f 5 5 5 f f 5 5 5 5 . 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
5 5 5 f f f f f f f f f 5 5 5 . 
5 5 5 5 f b b b b b f 5 5 5 5 . 
5 5 5 5 5 f b b b f 5 5 5 5 5 . 
. 5 5 5 5 5 f f f 5 5 5 5 5 . . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 . . 
. . 5 5 5 5 5 5 5 5 5 5 5 . . . 
. . . . 5 5 5 5 5 5 5 . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
controller.moveSprite(miSprite)
// @highlight
pizza = sprites.create(img`.`, SpriteKind.Food)
```


## {Paso 8}


- :mouse pointer: Elige tu pizza: haz clic en el cuadrado gris vacío de <br/>
``||variables(noclick):fijar [pizza] a objeto [ ] de tipo [Comida]||`` <br/>
para abrir el **editor de sprites**.

- :mouse pointer: Arriba, cambia a la pestaña **Galería**.
![Elegir la galería](/static/skillmap/assets/gallery.png)


- :mouse pointer: Elige tu pizza y luego haz clic en **Listo**.

~hint Enséñamelo 🔍

![Galería de imágenes](/static/tutorials/chase-the-pizza/gallery.gif)

hint~


💡 _¡También puedes dibujar tu propia pizza si quieres!_

```blockconfig.local
let pizza = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```


#### ~ tutorialhint
```blocks
let pizza: Sprite = null
let miSprite: Sprite = null
scene.setBackgroundColor(13)
miSprite = sprites.create(img`
. . . . 5 5 5 5 5 5 5 . . . . . 
. . 5 5 5 5 5 5 5 5 5 5 5 . . . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 . . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 . . 
5 5 5 5 f 5 5 5 5 f 5 5 5 5 5 . 
5 5 5 5 f f 5 5 5 f f 5 5 5 5 . 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
5 5 5 f f f f f f f f f 5 5 5 . 
5 5 5 5 f b b b b b f 5 5 5 5 . 
5 5 5 5 5 f b b b f 5 5 5 5 5 . 
. 5 5 5 5 5 f f f 5 5 5 5 5 . . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 . . 
. . 5 5 5 5 5 5 5 5 5 5 5 . . . 
. . . . 5 5 5 5 5 5 5 . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
controller.moveSprite(miSprite)
pizza = sprites.create(img`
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
`, SpriteKind.Food)
```



## {Paso 9}

**¡Haz que pase algo cuando los sprites se superpongan!**

---

- :paper plane: Abre ``||sprites:Objetos||`` y arrastra el contenedor<br/>
``||sprites:cuando [sprite] de tipo [Jugador] coincide con [otroSprite] de tipo [Comida]||``<br/>
a una zona **vacía** del área de trabajo.


🤷🏽‍♀️ _¿Necesitas ayuda? Haz clic abajo en la bombilla del círculo para ver qué bloques necesitas en este paso._



```blockconfig.local
let pizza = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```


#### ~ tutorialhint
```blocks
// @highlight
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {

})
```



## {Paso 10}

**Da un punto cuando los sprites se superpongan**

---

- :id card: Abre ``||info:Información||`` y arrastra<br/>
``||info:cambiar puntaje por [1]||``<br/>
al contenedor **vacío** <br/>
``||sprites(noclick):cuando [sprite] ... coincide con [otroSprite]||`` <br/>
que ya está en el área de trabajo.



```blockconfig.local
let pizza = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```


#### ~ tutorialhint
```blocks
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
    // @highlight
	info.changeScoreBy(1)
})
```





## {Paso 11}


- :binoculars: ¡Prueba tu juego!

¿Te has dado cuenta de que consigues DEMASIAAADOS puntos cuando tu sprite
se superpone con la pizza?

Lo arreglamos en el siguiente paso.




## {Paso 12}

**Teletransporta la pizza a un lugar aleatorio cada vez que los sprites se superpongan.**

~hint ¿Qué significa aleatorio? 🤷🏽‍♀️

---

Un número "aleatorio" es un valor que no puedes adivinar de antemano.

En Arcade usamos este bloque:

```block
randint(0, scene.screenWidth())
```

para conseguir un número aleatorio entre **0** y el **ancho de la pantalla**.

hint~

---

- :paper plane: Abre ``||sprites:Objetos||`` y arrastra <br/>
``||sprites:establecer [pizza] en la posición ...||``<br/>
**al final** del contenedor <br/>
``||sprites(noclick):cuando [sprite] ... coincide con [otroSprite]||`` <br/>
que ya está en el área de trabajo.


```blockconfig.local
let pizza = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```


#### ~ tutorialhint
```blocks
let pizza: Sprite = null
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
	info.changeScoreBy(1)
    // @highlight
    pizza.setPosition(randint(0, scene.screenWidth()), randint(0, scene.screenHeight()))
})
```




## {Paso 13}

**Empieza una cuenta regresiva cada vez que los sprites se superpongan.**

---

- :id card: Arrastra desde ``||info:Información||`` el bloque <br/>
``||info:iniciar cuenta atrás [3] (s)||`` <br/>
**al final** del contenedor <br/>
``||sprites(noclick):cuando [sprite] ... coincide con [otroSprite]||`` <br/>
que ya está en el área de trabajo.


```blockconfig.local
let pizza = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```


#### ~ tutorialhint
```blocks
let pizza: Sprite = null
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
	info.changeScoreBy(1)
    pizza.setPosition(randint(0, scene.screenWidth()), randint(0, scene.screenHeight()))
    // @highlight
    info.startCountdown(3)
})
```


## {Final}

**🎉 ¡Muy bien hecho! 🎉**

Has creado un juego de **Atrapa la pizza**.

Juega a tu juego. ¿Cuántos puntos consigues antes de que se acabe el tiempo?

Cuando termines de jugar, haz clic en **Listo** para compartir tu juego con tu familia y tus amigos.



```blockconfig.local
let pizza = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
```

#### ~ tutorialhint
```blocks
let pizza: Sprite = null
let miSprite: Sprite = null
scene.setBackgroundColor(13)
miSprite = sprites.create(img`
. . . . . 5 5 5 5 5 5 . . . . .
. . . 5 5 5 5 5 5 5 5 5 5 . . .
. . 5 5 5 5 5 5 5 5 5 5 5 5 . .
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 .
. 5 5 5 f f 5 5 5 5 f f 5 5 5 .
5 5 5 5 f f 5 5 5 5 f f 5 5 5 5
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
5 5 f 5 5 5 5 5 5 5 5 5 5 f 5 5
5 5 5 f 5 5 5 5 5 5 5 5 f 5 5 5
. 5 5 5 f 5 5 5 5 5 5 f 5 5 5 .
. 5 5 5 5 f f f f f f 5 5 5 5 .
. . 5 5 5 5 5 5 5 5 5 5 5 5 . .
. . . 5 5 5 5 5 5 5 5 5 5 . . .
. . . . . 5 5 5 5 5 5 . . . . .
`, SpriteKind.Player)
controller.moveSprite(miSprite)
pizza = sprites.create(img`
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
`, SpriteKind.Food)

sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
	info.changeScoreBy(1)
    pizza.setPosition(randint(0, scene.screenWidth()), randint(0, scene.screenHeight()))
    info.startCountdown(3)
})
```


```blockconfig.global
let pizza: Sprite = null

scene.setBackgroundColor(13)
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {})
randint(0, scene.screenWidth())
pizza.setPosition(randint(0, scene.screenWidth()), randint(0, scene.screenHeight()))
info.startCountdown(3)

```

```package
chase-the-pizza=github:kiki-lee/chase-the-pizza
```
