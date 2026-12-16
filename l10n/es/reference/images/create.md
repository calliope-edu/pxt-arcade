# crear

Crea una imagen de píxeles de un tamaño concreto.

```sig
image.create(0, 0)
```

Se crea una imagen rectangular vacía con el ancho y el alto indicados en píxeles. Vacía significa que todos los píxeles de la imagen son transparentes. Los colores de los píxeles los pones con las funciones de [imagen](/reference/images).

Puedes crear una imagen de tamaño cero (``width = 0`` y ``height = 0``), pero en realidad la función crea una imagen de un tamaño predeterminado.

## Parámetros

* **width**: la [cantidad](/types/number) de píxeles de ancho (dirección x) de la imagen.
* **height**: la [cantidad](/types/number) de píxeles de alto (dirección y) de la imagen.

## Devuelve

* una [imagen](/types/image) vacía (transparente) del tamaño deseado.

## Ejemplo #example

Crea una imagen de 32 x 32 y dibuja un borde naranja alrededor.

```blocks
let orangeBox = image.create(32, 32)
for (let i = 0; i < 32; i++) {
    orangeBox.setPixel(0, i, 13)
    orangeBox.setPixel(i, 0, 13)
    orangeBox.setPixel(i, 31, 13)
    orangeBox.setPixel(31, i, 13)
}
let boxSprite = sprites.create(orangeBox)
```

## Véase también #seealso

[imagen](/reference/images)