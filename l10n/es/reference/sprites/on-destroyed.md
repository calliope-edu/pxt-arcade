# al destruir

Ejecuta código cuando se destruye un objeto de un tipo determinado.

```sig
sprites.onDestroyed(0, function (sprite) {
	
})
```

## Parámetros

* **kind**: el tipo de objeto cuyo evento de destrucción se espera.
* **handler**: el código que se ejecuta cuando se destruye el objeto.

## Ejemplo #example

Crea un objeto ``Ghost`` y fija su ``lifespan`` en `1500`. Ganas el juego cuando se destruye el fantasma.

```blocks
namespace SpriteKind {
    export const Ghost = SpriteKind.create()
}
let ghost: Sprite = null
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
ghost.setFlag(SpriteFlag.Ghost, true)
ghost.lifespan = 1500
sprites.onDestroyed(SpriteKind.Ghost, function (sprite) {
    game.gameOver(true)
})
```

## Véase también #seealso

[destruir](/reference/sprites/sprite/destroy)
