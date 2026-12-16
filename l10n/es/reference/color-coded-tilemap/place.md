# colocar

Coloca un objeto en el centro de una tesela del escenario.

```sig
scene.getTile(0, 0).place(null)
```

Puedes colocar un objeto justo encima de una tesela. Si tienes un objeto de tipo [tesela](/reference/color-coded-tilemap/tile) del mapa de teselas, usa simplemente **place** para colocar un objeto encima.

## Parámetros

* **sprite**: el objeto que se coloca en la tesela.

## Ejemplo #example

Crea un mapa de teselas con varias teselas distintas. Crea un objeto redondo. Elige la tesela de la posición (1, 1) del mapa de teselas y coloca el objeto encima.

```blocks
let miSprite: Sprite = null
scene.setTileMap(img`
. . . . . . . . 3 . 
. 2 . . . . . . . . 
. . . . . 8 . . . . 
. . . . . . . b . . 
. . 8 . 6 . . . . . 
. . . . . . 4 . . . 
. a . . . . . . . . 
. . . . . . . . e . 
`)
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
let tileDock = scene.getTile(1, 1)
tileDock.place(miSprite)
```

## Véase también #seealso

[obtener tesela](/reference/color-coded-tilemap/get-tile)

```package
color-coded-tilemap
```