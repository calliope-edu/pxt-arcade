# rellenar

Pone todos los píxeles de una imagen de un color.

```sig
image.create(0,0).fill(0)
```

## Parámetros

* **c**: el [número](/types/number) del color que se pone en todos los píxeles de la imagen. Los números de color son valores entre `0` y `15` que eligen un color de la paleta de colores actual.

## Ejemplo #example

Rellena toda una imagen con píxeles azules. Rellena un rectángulo pequeño en el centro de la imagen con píxeles amarillos.

```blocks
let showBlue: Sprite = null
let blueRect: Image = null
blueRect = image.create(32, 32)
blueRect.fill(3)
blueRect.fillRect(8, 8, 16, 16, 14)
showBlue = sprites.create(blueRect)
```

## Véase también #seealso

[rellenar rectángulo](/reference/images/image/fill-rect),
[reemplazar](/reference/images/image/replace)
