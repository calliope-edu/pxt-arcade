# rellenar rectángulo

Pone todos los píxeles de una zona rectangular de una imagen de un color.

```sig
image.create(0,0).fillRect(0,0,0,0,0)
```

Puedes rellenar de una vez con un color todos los píxeles de una zona rectangular. El rectángulo de relleno puede ser toda la imagen o una parte más pequeña.

## Parámetros

* **x**: un [número](/types/number) que es la posición horizontal del píxel de la esquina superior izquierda del rectángulo de relleno.
* **y**: un [número](/types/number) que es la posición vertical del píxel de la esquina superior izquierda del rectángulo de relleno.
* **w**: un [número](/types/number) que es el ancho del rectángulo de relleno en píxeles.
* **h**: un [número](/types/number) que es el alto del rectángulo de relleno en píxeles.
* **c**: el [número](/types/number) del color que se pone en todos los píxeles del rectángulo. Los números de color son valores entre `0` y `15` que eligen un color de la paleta de colores actual.

## Ejemplos #example

### Cuadrado en el centro #ex1

Rellena toda una imagen con píxeles azules. Rellena un rectángulo pequeño en el centro de la imagen con píxeles amarillos.

```blocks
let showBlue: Sprite = null
let blueRect: Image = null
blueRect = image.create(32, 32)
blueRect.fill(3)
blueRect.fillRect(8, 8, 16, 16, 14)
showBlue = sprites.create(blueRect)
```

### Tablero de ajedrez

Crea un tablero de ajedrez rellenando casillas oscuras sobre un fondo blanco.

```blocks
let showBoard: Sprite = null
let chessBoard: Image = null
chessBoard = image.create(64, 64)
chessBoard.fill(1)
for (let row = 0; row <= 7; row++) {
    for (let col = 0; col <= 3; col++) {
        if (row % 2 == 1) {
            chessBoard.fillRect(col * 16, row * 8, 8, 8, 8)
        } else {
            chessBoard.fillRect(col * 16 + 8, row * 8, 8, 8, 8)
        }
    }
}
showBoard = sprites.create(chessBoard)
```

## Véase también #seealso

[rellenar](/reference/images/image/fill),
[dibujar rectángulo](/reference/images/image/draw-rect)
