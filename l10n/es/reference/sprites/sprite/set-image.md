# fijar imagen

Pon una imagen nueva al objeto.

```sig
sprites.create(null).setImage(null)
```

La imagen que tiene ahora el objeto se sustituye por la imagen nueva. El objeto muestra la imagen nueva.

## Parámetros

* **img**: una [imagen](/types/image) que se pone al objeto.

## Ejemplo #example

Crea dos imágenes de bloques cuadrados, una con píxeles verdes y otra con píxeles naranjas. Cada segundo, pon alternando la imagen verde o la naranja al objeto de la pantalla.

```blocks
let miSprite: Sprite = null
let image2: Image = null
let image1: Image = null
let toggle = false
image1 = image.create(32, 32)
image2 = image1.clone()
image1.fill(7)
image2.fill(4)
miSprite = sprites.create(image1, 0)
game.onUpdateInterval(1000, function () {
    if (toggle) {
        miSprite.setImage(image1)
    } else {
        miSprite.setImage(image2)
    }
    toggle = !(toggle)
})
```

## Véase también #seealso

[imagen](/reference/sprites/sprite/image)
