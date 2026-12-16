# runtime

Obtiene el tiempo en milisegundos desde que empezó el juego.

```sig
game.runtime()
```

## Devuelve

* un [número](/types/number) que indica el tiempo en milisegundos desde que empezó el juego.

## Ejemplo #Example

Mueve un objeto por la pantalla. Cuando hayan pasado `5` segundos, detén el objeto y muestra el tiempo de juego.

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
miSprite.vx = 10
pause(5000)
miSprite.vx = 0
game.showLongText("Tiempo de juego = " + game.runtime(), DialogLayout.Bottom)
```

## Véase también #seealso

[start countdown](/reference/info/start-countdown)