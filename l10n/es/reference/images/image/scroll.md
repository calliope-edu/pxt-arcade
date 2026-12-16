# desplazar

Desplaza los píxeles de una imagen hacia arriba, abajo, la derecha o la izquierda.

```sig
image.create(0, 0).scroll(0, 0)
```

Las imágenes se desplazan un número de filas o columnas de píxeles (la distancia de desplazamiento). Una imagen puede incluso desplazarse a la vez por filas y por columnas. La dirección depende del signo (-) de la distancia de desplazamiento. Para desplazar hacia arriba, usa un valor negativo. Hacia la izquierda también usas un valor negativo. Hacia abajo o hacia la derecha usas valores positivos.

Desplazar es una operación _destructiva_. Esto significa que los píxeles que salen de la imagen se pierden y no se pueden volver a meter. Al desplazar, las posiciones originales de los píxeles desplazados se sustituyen por píxeles transparentes.

## Parámetros

* **dx**: el [número](/types/number) de píxeles que se desplaza la imagen hacia la izquierda o la derecha. Usa un valor negativo para desplazar hacia la izquierda.
* **dy**: el [número](/types/number) de píxeles que se desplaza la imagen hacia arriba o hacia abajo. Usa un valor negativo para desplazar hacia arriba.

## Ejemplos #example

### Franjas de color #ex1

Desplaza hacia arriba una imagen con 15 franjas de color hasta que desaparezca.

```blocks
let showBands: Sprite = null
let colorBands: Image = null
let scrollCount = 0
scrollCount = 16
colorBands = img`
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 
4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 
9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 
a a a a a a a a a a a a a a a a 
b b b b b b b b b b b b b b b b 
c c c c c c c c c c c c c c c c 
d d d d d d d d d d d d d d d d 
e e e e e e e e e e e e e e e e 
f f f f f f f f f f f f f f f f 
`
showBands = sprites.create(colorBands)
game.onUpdateInterval(500, function () {
    if (scrollCount > 0) {
        colorBands.scroll(0, -1)
        scrollCount += -1
    }
})
```

### Desplazar en diagonal #ex2

Desplaza un cuadrado verde en diagonal hacia abajo a la derecha.

```blocks
let showSquare: Sprite = null
let greenSquare: Image = null
greenSquare = image.create(32, 32)
greenSquare.fill(6)
showSquare = sprites.create(greenSquare)
game.onUpdateInterval(500, function () {
    greenSquare.scroll(1, 1)
})
```

## Véase también #seealso

[voltear horizontalmente](/reference/images/image/flip-x),
[voltear verticalmente](/reference/images/image/flip-y)