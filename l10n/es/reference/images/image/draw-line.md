# dibujar línea

Dibuja una línea desde un punto de una imagen hasta otro punto.

```sig
image.create(0,0).drawLine(0,0,0,0,0)
```

Los píxeles están en puntos de la imagen. Un punto es una _coordenada_, es decir, dos valores para la posición horizontal y la vertical. Una línea se dibuja poniendo el color de los píxeles que hay justo entre dos coordenadas. La línea tiene un píxel de ancho.

## Parámetros

* **x0**: un [número](/types/number) para la posición horizontal del píxel de la primera coordenada.
* **y0**: un [número](/types/number) para la posición vertical del píxel de la primera coordenada.
* **x1**: un [número](/types/number) para la posición horizontal del píxel de la segunda coordenada.
* **y1**: un [número](/types/number) para la posición vertical del píxel de la segunda coordenada.
* **c**: el [número](/types/number) del color de los píxeles de la línea. Los números de color son valores entre `0` y `15` que eligen un color de la paleta de colores actual.

## Ejemplo #example

Dibuja una `X` grande en una imagen trazando dos líneas diagonales.

```blocks
let showBigX: Sprite = null
let drawBigX: Image = null
drawBigX = image.create(32, 32)
drawBigX.fill(1)
drawBigX.drawLine(0, 0, 31, 31, 10)
drawBigX.drawLine(0, 31, 31, 0, 10)
showBigX = sprites.create(drawBigX)
```

## Véase también #seealso

[dibujar rectángulo](/reference/images/image/draw-rect)

