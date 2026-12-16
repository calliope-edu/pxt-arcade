# Obtener tesela

Obtiene una tesela de imagen de una posición del mapa de teselas.

```sig
scene.getTile(0, 0)
```

## Parámetros

* **col**: la columna de la tesela en el mapa de teselas.
* **row**: la fila de la tesela en el mapa de teselas.

## Devuelve

* una [tesela](/reference/color-coded-tilemap/tile) de una posición del mapa de teselas.

## Ejemplo #example

Crea un escenario con un mapa de teselas con teselas de borde y dos teselas en el centro. Sustituye las teselas del centro por las teselas de borde.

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

[fijar tesela](/reference/color-coded-tilemap/set-tile),
[fijar tesela en](/reference/color-coded-tilemap/set-tile-at)

```package
color-coded-tilemap
```