# obtener píxel

Obtiene el número de color de un píxel en una posición de una imagen.

```sig
image.create(0, 0).getPixel(0, 0)
```

# Parámetros

* **x**: un [número](/types/number) que es la posición horizontal del píxel.
* **y**: un [número](/types/number) que es la posición vertical del píxel.

## Devuelve

* un [número](/types/number) que es el color del píxel en la posición **x** e **y** de la imagen. El número de color es un valor entre `0` y `15`.

## Ejemplo #example

Rellena una imagen al azar con distintos colores. Cambia el color de un píxel del centro si es amarillo.

```blocks
let showColors: Sprite = null
let randoColors: Image = null
randoColors = image.create(16, 16)
for (let y = 0; y <= 15 - 1; y++) {
    for (let x = 0; x <= 15 - 1; x++) {
        randoColors.setPixel(x, y, Math.randomRange(0, 15))
    }
}
if (randoColors.getPixel(8, 8) == 14) {
    randoColors.setPixel(8, 8, 1)
}
```

## Véase también #seeaslo

[imagen](/types/image),
[fijar píxel](/reference/images/image/set-pixel)