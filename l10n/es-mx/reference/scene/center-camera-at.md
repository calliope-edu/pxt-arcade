# centrar la cámara en

Centra la vista de la cámara en una posición del escenario.

```sig
scene.centerCameraAt(0, 0)
```

Puede que tu escenario sea más grande que la pantalla. Para llevar una parte del escenario a la vista de la pantalla, puedes centrar la vista de la _cámara_ en una posición del escenario.

## Parámetros

* **x**: un [número](/types/number): la posición horizontal del escenario en la que se centra la vista de la cámara.
* **y**: un [número](/types/number): la posición vertical del escenario en la que se centra la vista de la cámara.

## Ejemplo #example

Crea un mapa de teselas 1,5 veces más grande que la pantalla. Dibuja con teselas un patrón en "X" en el escenario. Centra la vista de la cámara al azar en cada una de las esquinas del escenario.

```blocks
let sceneMap: Image = null
let baseTile: Image = null
let sceneY = 0
let corner = 0
let sceneX = 0
sceneX = scene.screenWidth() * 3 / 2
sceneY = scene.screenHeight() * 3 / 2
sceneX = sceneX - sceneX % 8
sceneY = sceneY - sceneY % 8
baseTile = image.create(8, 8)
baseTile.fill(8)
sceneMap = image.create(sceneX / 8, sceneY / 8)
scene.setTile(8, baseTile)
sceneMap.fill(8)
sceneMap.drawRect(0, 0, sceneX / 8, sceneY / 8, 3)
sceneMap.drawLine(0, 0, sceneX / 8, sceneY / 8, 3)
sceneMap.drawLine(0, sceneY / 8, sceneX / 8, 0, 3)
scene.setTileMap(sceneMap)
game.onUpdateInterval(500, function () {
    corner = Math.randomRange(0, 3)
    if (corner == 0) {
        scene.centerCameraAt(0, 0)
    } else if (corner == 1) {
        scene.centerCameraAt(sceneX - 1, 0)
    } else if (corner == 2) {
        scene.centerCameraAt(0, sceneY - 1)
    } else {
        scene.centerCameraAt(sceneX - 1, sceneY - 1)
    }
})
```
## Véase también #seealso

[cámara sigue al objeto](/reference/scene/camera-follow-sprite)
