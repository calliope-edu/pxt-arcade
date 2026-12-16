# imagen de fondo

Obtiene la imagen de fondo de la pantalla.

```sig
scene.backgroundImage()
```

Puedes obtener la imagen de fondo actual de la pantalla. La imagen de fondo siempre está detrás de todas las demás imágenes de la pantalla.

## Devuelve

* la [imagen](/types/image) fijada como fondo de la pantalla.

## Ejemplo #example

Crea una imagen vacía del tamaño de la pantalla. Llena la imagen con cuatro cuadrados de colores. Pon la imagen como fondo de la pantalla y rota los colores cada `2` segundos.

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
    let curImage = scene.backgroundImage();
    curImage.replace(4, 0)
    curImage.replace(10, 4)
    curImage.replace(7, 10)
    curImage.replace(14, 7)
    curImage.replace(0, 14)
})
```

## Véase también #seealso

[fijar imagen de fondo](/reference/scene/set-background-image)
