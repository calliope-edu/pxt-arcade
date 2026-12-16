# cuando se superpone con una tesela

Ejecuta código cuando un sprite se superpone con un tipo de tesela concreto.

```sig
scene.onOverlapTile(0, 0, function (sprite) {
	
})
```

Puedes detectar cuándo un sprite en movimiento toca una tesela del escenario. Cuando tu sprite toca una tesela con la imagen indicada, puedes ejecutar código. Tú eliges tanto el tipo de sprite que se comprueba como el tipo de tesela con el que debe chocar.

Cuando se detecta la superposición con la tesela, recibes el sprite del tipo elegido en el parámetro **sprite** de **handler**. La posición de la [tesela](/types/tile) está en el parámetro **tile**.

Un sprite se superpone con una tesela cuando se tocan los bordes exteriores de sus imágenes. Si un sprite tiene activada la marca ``ghost``, se ignora cualquier contacto con la tesela.

## Parámetros

* **kind**: el tipo de sprite para el que se comprueba la superposición.
* **image**: la imagen de la tesela con la que se comprueba la superposición.
* **handler**: el código que se ejecuta cuando el sprite hace contacto.
>* **sprite**: el sprite que se ha superpuesto con la tesela.
>* **tile**: la posición de la tesela con la que se ha superpuesto.

## Ejemplo #example

Construye en el escenario un muro de ladrillos con teselas. Con **A**, envía un sprite ``Ghost`` hacia la pared y mira cómo se detiene. Cuando se pulse el botón **B**, cambia el valor de la marca ``ghost`` y observa si el fantasma choca con la pared o la atraviesa.

```blocks
enum SpriteKind {
    Ghost,
    Ball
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
// TODO tiles.setTilemap(tiles.createTilemap(null, 0, 8 ** 8, 9)); 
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

[choca con tesela](/reference/sprites/sprite/is-hitting-tile),
[tipo de tesela en](/reference/sprites/sprite/tile-kind-at),
[se superpone con](/reference/sprites/sprite/overlaps-with),
[fijar marca](/reference/sprites/sprite/set-flag)
