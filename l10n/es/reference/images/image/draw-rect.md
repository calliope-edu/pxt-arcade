# dibujar rectángulo

Dibuja el contorno de un rectángulo en un color de píxel.

```sig
image.create(0,0).drawRect(0,0,0,0,0)
```

Se dibuja el contorno de un rectángulo en una imagen. La línea tiene un píxel de ancho y se dibuja en el color que elijas.

## Parámetros

* **x**: un [número](/types/number) para la posición horizontal del píxel de la esquina superior izquierda del rectángulo.
* **y**: un [número](/types/number) para la posición vertical del píxel de la esquina superior izquierda del rectángulo.
* **w**: un [número](/types/number) para el ancho del rectángulo en píxeles.
* **h**: un [número](/types/number) para el alto del rectángulo en píxeles.
* **c**: el [número](/types/number) del color con el que se dibuja el contorno. Los números de color son valores entre `0` y `15` que eligen un color de la paleta de colores actual.

## Ejemplo #example

Rellena toda una imagen con píxeles azules. Dibuja un contorno rojo alrededor de la imagen.

```blocks
let showBlue: Sprite = null
let blueRect: Image = null
blueRect = image.create(32, 32)
blueRect.fill(3)
blueRect.drawRect(0, 0, 32, 32, 10)
showBlue = sprites.create(blueRect)
```

## Véase también #seealso

[rellenar rectángulo](/reference/images/image/fill-rect),
[dibujar línea](/reference/images/image/draw-line)


