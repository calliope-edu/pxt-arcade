# al chocar con tesela

Ejecuta código cuando un objeto toca una tesela de pared.

```sig
scene.onHitTile(0, 0, function (sprite) {
	
})
```

Puedes detectar cuándo un objeto que se mueve toca una tesela del escenario. Si tu objeto toca una tesela definida como pared (``wall`` está en ``ON``), puedes ejecutar código en ese momento. Eliges tanto el tipo de objeto que se comprueba como el tipo de tesela con el que choca.

Cuando se detecta un choque con una pared, recibes el objeto del tipo que quieres en el parámetro **sprite** del **handler**.

Un objeto choca con una pared cuando se tocan los bordes exteriores de sus imágenes. Si un objeto tiene activado el indicador ``ghost``, no se detecta el contacto con la tesela de pared.

## Parámetros

* **kind**: el tipo de objeto que se comprueba si choca con una pared.
* **type**: el tipo de tesela de pared con la que se comprueba el choque.
* **handler**: el código que se ejecuta cuando el objeto toca la tesela.
>* **sprite**: el objeto que ha chocado con la tesela de pared.

## Ejemplo #example

Construye en el escenario un muro de ladrillos con teselas. Usa **A** para enviar un objeto ``Ghost`` hacia la pared y mira cómo se para. Cuando se pulse el botón **B**, cambia el valor del indicador ``ghost`` y mira si el objeto fantasma choca con la pared o la atraviesa.

```blocks
namespace SpriteKind {
    export const Ghost = SpriteKind.create()
    export const Ball = SpriteKind.create()
}
let ghost: Sprite = null
scene.setTile(2, img`
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 f 2 1 
1 2 2 f 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 f 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 f 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 f 2 2 2 f 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 f 2 2 2 2 2 2 2 2 f 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 f 2 2 2 2 f 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
`, true)
scene.setTileMap(img`
. . . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. . . . . . . . . . 
`)
ghost = sprites.create(img`
. . . . . . d d d d d . . . . . 
. . . d d d d 1 1 1 d d d . . . 
. . d d 1 1 1 1 1 1 1 1 d d . . 
. . d 1 1 1 1 1 1 1 1 1 1 d . . 
. . d 1 1 1 1 1 1 1 1 1 1 d d . 
. d d 1 1 1 f 1 1 1 f 1 1 1 d . 
. d 1 1 1 1 1 1 1 1 1 1 1 1 d d 
. d 1 1 1 1 1 1 1 1 1 1 1 1 1 d 
. d 1 1 1 1 1 1 1 1 1 1 1 1 1 d 
d d 1 1 1 1 1 1 f f 1 1 1 1 1 d 
d 1 1 1 1 1 1 1 f f 1 1 1 1 1 d 
d 1 1 1 1 1 1 1 1 1 1 1 1 1 1 d 
d 1 1 1 1 1 1 1 d 1 1 1 1 1 1 d 
d 1 d d d 1 1 d d d d 1 d 1 1 d 
d d d . d d d d . . d d d d d d 
d d . . . d d . . . . d . . d d 
`, SpriteKind.Ghost)
ghost.right = scene.screenWidth() - 1
scene.onHitTile(SpriteKind.Ghost, 2, function (sprite) {
    sprite.say("Ouch!", 200)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    ghost.setFlag(SpriteFlag.Ghost, false)
    ghost.right = scene.screenWidth() - 1
    ghost.vx = - 100
}) 
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    ghost.setFlag(SpriteFlag.Ghost, true)
    ghost.right = scene.screenWidth() - 1
    ghost.vx = - 100
})
```

## Véase también #seealso

[choca con pared](/reference/sprites/sprite/is-hitting-wall),
[tesela chocada desde](/reference/sprites/sprite/tile-hit-from),
[se superpone con](/reference/sprites/sprite/overlaps-with),
[fijar indicador](/reference/sprites/sprite/set-flag)

```package
color-coded-tilemap
```
