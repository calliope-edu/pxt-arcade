# reemplazar

Reemplaza todos los píxeles de un color por píxeles de otro color.

```sig
image.create(0, 0).replace(0, 0)
```

## Parámetros

* **from**: el [número](/types/number) de color de los píxeles que se van a cambiar.
* **to**: el [número](/types/number) de color de los píxeles nuevos.

## Ejemplo #example

Crea un cuadrado de colores al azar y luego reemplaza colores al azar hasta que el cuadrado tenga un solo color.

```blocks
let colorBlock = image.create(32, 32)
for (let y = 0; y < 32; y++) {
    for (let x = 0; x < 32; x++) {
        colorBlock.setPixel(x, y, Math.randomRange(0, 15))
    }
}
let showBlock = sprites.create(colorBlock)
game.onUpdateInterval(500, function () {
    colorBlock.replace(Math.randomRange(0, 15), Math.randomRange(0, 15))
})
```

## Véase también #seealso

[rellenar](/reference/images/image/fill)