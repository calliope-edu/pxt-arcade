# reiniciar juego

Reinicia el juego.

```sig
game.reset()
```

Al reiniciar el juego, el programa del juego se detiene y luego vuelve a empezar. Si el juego se ejecuta en un dispositivo, es lo mismo que pulsar el botón de reinicio (reset).

## Ejemplo #example

Haz que un objeto vaya desde el borde izquierdo de la pantalla hacia la derecha. Cuando el objeto llegue al borde derecho de la pantalla, reinicia el programa del juego.

```blocks
enum SpriteKind {
    Player,
    Enemy
}
let miSprite: Sprite = null
miSprite = sprites.create(img`
. . . . . 2 2 2 2 2 2 . . . . . 
. . 2 2 2 2 2 2 2 2 2 2 2 2 . . 
. 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
. 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
. 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
. 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
. 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
. 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
. . 2 2 2 2 2 2 2 2 2 2 2 2 . . 
. . . . . 2 2 2 2 2 2 . . . . . 
`, SpriteKind.Player)
miSprite.left = 0
miSprite.vx = 30
game.onUpdate(function () {
    if (miSprite.right > scene.screenWidth()) {
        game.reset()
    }
})
```

## Véase también #seealso

[fin del juego](/reference/game/over)