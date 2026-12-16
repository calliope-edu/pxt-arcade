# Obtener teselas por tipo

Obtiene una lista de las teselas del mapa de teselas que tienen el mismo índice de color.

```sig
scene.getTilesByType(0)
```

Todas las teselas del mapa de teselas con el **index** elegido se devuelven en un arreglo de [teselas](/reference/color-coded-tilemap/tile). Con este arreglo puedes cambiar o sustituir las teselas como grupo.

## Parámetros

* **index**: el índice de color de las teselas para las que se crea una lista.

## Devuelve

* un [arreglo](/types/array) de [teselas](/reference/color-coded-tilemap/tile) del mapa de teselas que tienen el mismo **index** de color.

## Ejemplo #example

Obtén una lista de todas las teselas del centro del mapa de teselas. Sustitúyelas todas por el tipo de tesela del borde.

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
2 8 . . . 8 . . . 2 
2 . 8 . 8 . 8 . 8 2 
2 . . 8 . . . 8 . 2 
2 . 8 . 8 . 8 . 8 2 
2 8 . . . 8 . . . 2 
2 2 2 2 2 2 2 2 2 2 
. . . . . . . . . . 
`)
for (let tile of scene.getTilesByType(8)) {
    scene.setTileAt(tile, 2)
    pause(500)
}
```

## Véase también #seealso

[obtener tesela](/reference/color-coded-tilemap/get-tile),
[fijar tesela en](/reference/color-coded-tilemap/set-tile-at)

```package
color-coded-tilemap
```