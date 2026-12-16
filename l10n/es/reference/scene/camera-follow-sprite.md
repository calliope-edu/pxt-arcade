# cámara sigue al objeto

Haz que el escenario del juego siga el movimiento de un sprite.

```sig
scene.cameraFollowSprite(null)
```

Puede que el escenario de tu juego no tenga el mismo tamaño que la pantalla. Si el escenario es más grande que la pantalla, tus sprites pueden salirse del borde de la pantalla. El sprite sigue en el escenario, pero ya no se ve. Para que tu sprite siga visible en la pantalla, puedes hacer que la _cámara_ del escenario siga al sprite mientras se mueve por el escenario.

Mientras un sprite está en una parte del escenario que se ve en la pantalla, al moverse va a otro sitio de la pantalla. Si la cámara sigue al sprite y este se mueve a una posición fuera de la vista de la pantalla, el sprite se queda en el centro de la pantalla y lo que se mueve es el escenario. Así parece que una cámara se mueve por el escenario.

## Parámetros

* un [sprite](/types/sprite) al que sigue la cámara del escenario.

## Ejemplo #example

Crea un mapa de teselas que forme un escenario más grande que la pantalla. Mueve un sprite de un lado de la pantalla al otro. Haz que la cámara del escenario siga al sprite mientras se mueve hacia el borde del escenario.

```blocks
let sceneMap: Image = null
let baseTile: Image = null
let ball: Sprite = null
let sceneX = 0
let sceneY = 0
sceneX = scene.screenWidth() * 3 / 2
sceneY = scene.screenHeight()
sceneX = sceneX - sceneX % 16
sceneY = sceneY - sceneY % 16
baseTile = image.create(16, 16)
baseTile.fill(4)
scene.setTile(4, baseTile)
sceneMap = image.create(sceneX / 16, sceneY / 16)
sceneMap.fill(4)
sceneMap.drawLine(0, 0, 0, sceneY / 16, 9)
sceneMap.drawLine(sceneX / 16, 0, sceneX /16, sceneY / 16, 9)
sceneMap.drawLine(sceneX / 32, 0, sceneX / 32, sceneY / 16, 7)

scene.setTileMap(sceneMap)
ball = sprites.create(img`
. . . . f f f f f f f f . . . . 
. . f e e e e e e e e e e f . . 
. f e e e e e e e e e e e e f . 
. f e e e e e e e e e e e e f . 
f e e e e e e e e e e e e e e f 
f e e e e e e e e e e e e e e f
f e e e e e e e e e e e e e e f 
f e e e e e e e e e e e e e e f 
f e e e e e e e e e e e e e e f 
f e e e e e e e e e e e e e e f 
. f e e e e e e e e e e e e f .
. f e e e e e e e e e e e e f .
. . f e e e e e e e e e e f . .
. . . . f f f f f f f f . . . . 
`)
ball.vx = 70
scene.cameraFollowSprite(ball)
game.onUpdate(function () {
    if (ball.x < 16 || ball.x > sceneX - 16) {
        ball.vx = ball.vx * -1
    }
})
```

## Véase también #seealso

[centrar la cámara en](/reference/scene/center-camera-at)
