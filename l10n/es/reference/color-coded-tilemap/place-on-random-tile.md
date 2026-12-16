# colocar en una tesela aleatoria

Coloca un objeto en el centro de una tesela aleatoria del escenario.

```sig
scene.placeOnRandomTile(null, 0)
```

Puedes colocar un objeto justo encima de una tesela aleatoria del mapa de teselas. Indica el número de color del tipo de tesela en cuyas teselas se debe colocar el objeto.


## Parámetros

* **sprite**: el objeto que se coloca en la tesela.
* **color**: el [número](/types/number) de color de la tesela entre las que se elige al azar.

## Ejemplo #example

Crea un mapa de teselas con varias teselas distintas. Crea un objeto redondo. Coloca el objeto al azar en una tesela con el número de color `8`.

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
scene.placeOnRandomTile(miSprite, 8)
```

## Véase también #seealso

[obtener tesela](/reference/color-coded-tilemap/get-tile)

```package
color-coded-tilemap
```