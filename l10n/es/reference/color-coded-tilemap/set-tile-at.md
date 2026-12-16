# fijar tesela en

Sustituye una tesela del mapa de teselas por otra tesela.

```sig
scene.setTileAt(null, 0)
```

Una tesela del mapa de teselas tiene el tipo [tesela](/reference/color-coded-tilemap/tile). Puedes cambiar esta tesela indicando su objeto de tipo [tesela](/reference/color-coded-tilemap/tile) y el índice de otra tesela. El mapa de teselas cambia para que la tesela nueva ocupe la posición en la que estaba la antigua.

## Parámetros

* **tile**: el objeto [tesela](/reference/color-coded-tilemap/tile) que se quiere sustituir.
* **index**: el índice de color de la tesela que sustituye a la anterior.

## Ejemplo #example

Crea un escenario con un mapa de teselas con teselas de borde y dos teselas en el centro. Sustituye las teselas del centro por las teselas del borde.

```blocks
scene.setTile(2, img`
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
a a a a a a a a a a a a a a a a 
`)
scene.setTileMap(img`
2 2 2 2 2 2 2 2 2 2 
2 . . . . . . . . 2 
2 . . . . . . . . 2 
2 . . . 1 1 . . . 2 
2 . . . . . . . . 2 
2 . . . . . . . . 2 
2 2 2 2 2 2 2 2 2 2 
. . . . . . . . . . 
`)
pause(1000)
scene.setTileAt(scene.getTile(4, 3), 2)
pause(1000)
scene.setTileAt(scene.getTile(5, 3), 2)
```

## Véase también #seealso

[fijar tesela](/reference/color-coded-tilemap/set-tile), [obtener tesela](/reference/color-coded-tilemap/get-tile)

```package
color-coded-tilemap
```