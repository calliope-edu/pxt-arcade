# fijar imagen de fondo

Fija una imagen como fondo de la pantalla.

```sig
scene.setBackgroundImage(null)
```

Puedes fijar una imagen como fondo de la pantalla. La imagen de fondo siempre está detrás de las demás imágenes que se muestran en la pantalla.

## Parámetros

* **img**: la [imagen](/types/image) que quieres fijar como fondo de la pantalla.

## Ejemplo #example

Crea una imagen vacía del tamaño de la pantalla. Llena la imagen con cuatro cuadrados de colores. Fija la imagen como fondo de la pantalla y rota los colores cada `2` segundos.

```blocks
let screenY = 0
let backImage: Image = null
let screenX = 0
screenX = scene.screenWidth()
screenY = scene.screenHeight()
backImage = image.create(screenX, screenY)
backImage.fillRect(0, 0, screenX / 2, screenY / 2, 7)
backImage.fillRect(screenX / 2, 0, screenX / 2, screenY / 2, 10)
backImage.fillRect(0, screenY / 2, screenX / 2, screenY / 2, 14)
backImage.fillRect(screenX / 2, screenY / 2, screenX / 2, screenY / 2, 4)
scene.setBackgroundImage(backImage)
game.onUpdateInterval(2000, function () {
    backImage.replace(4, 0)
    backImage.replace(10, 4)
    backImage.replace(7, 10)
    backImage.replace(14, 7)
    backImage.replace(0, 14)
})
```

## Véase también #seealso

[imagen de fondo](/reference/scene/background-image),
[fijar color de fondo](/reference/scene/set-background-color)
