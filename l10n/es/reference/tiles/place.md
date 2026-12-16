# colocar

Pone un sprite en el centro de una tesela elegida.

```sig
tiles.getTileLocation(0, 0).place(null)
```

Puedes poner un sprite directamente sobre una tesela. Si tienes la posición de una [tesela](/types/tile) del mapa de teselas, usa simplemente **colocar** para ponerle un sprite encima.

## Parámetros

* **sprite**: el sprite que se pone sobre la tesela.

## Ejemplo #example

Crea un mapa de teselas con varias teselas distintas. Crea un sprite redondo. Elige la tesela en la posición (1, 1) del mapa de teselas y coloca el sprite sobre ella.

```blocks
let miSprite: Sprite = null
// TODO tiles.setTilemap(tiles.createTilemap(null, 0, 8 ** 8, 9)); 
miSprite = sprites.create(img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . 7 7 7 7 7 7 . . . . . 
. . . 7 7 7 7 7 7 7 7 7 7 . . . 
. . . 7 7 7 7 7 7 7 7 7 7 . . . 
. . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
. . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
. . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
. . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
. . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
. . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
. . . 7 7 7 7 7 7 7 7 7 7 . . . 
. . . 7 7 7 7 7 7 7 7 7 7 . . . 
. . . . . 7 7 7 7 7 7 . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`, SpriteKind.Player)
pause(1000)
let tileDock = tiles.getTileLocation(1, 1)
tileDock.place(miSprite)
```

## Véase también #seealso

[obtener posición de tesela](/reference/tiles/get-tile-location)
