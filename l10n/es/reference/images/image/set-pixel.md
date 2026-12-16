# fijar píxel

Pone el color en una posición de píxel de una imagen.

```sig
image.create(0,0).setPixel(0,0,0)
```

Los píxeles son puntos de color sueltos de una [imagen](/types/image). Los píxeles están ordenados en columnas (su valor ``x``) y filas (su valor ``y``). Todos los píxeles juntos forman el rectángulo de la imagen. Puede que algunos píxeles no tengan color (transparentes) y otros tengan un valor de color.

## Parámetros

* **x**: el [número](/types/number) de columna de la posición del píxel.
* **y**: el [número](/types/number) de fila de la posición del píxel.
* **c**: el [número](/types/number) del nuevo color para la posición de píxel **x** e **y**. Los números de color son valores entre `0` y `15` que eligen un color de la paleta de colores actual.

## Ejemplo #example

Crea un patrón de "rayado" en una imagen poniendo el color de cada segundo píxel en cada fila.

```blocks
let hatch: Image = null
let patch: Sprite = null
hatch = image.create(32, 32)
for (let y = 0; y <= 31; y++) {
    for (let x = 0; x <= 15; x++) {
    	if (y % 2 > 0)
        {
            hatch.setPixel(x * 2 + 1, y, 10)
        } else {
            hatch.setPixel(x * 2, y, 10)        
        }
    }
}
patch = sprites.create(hatch)
```

## Véase también #seealso

[imagen](/types/image),
[obtener píxel](/reference/images/image/get-pixel)