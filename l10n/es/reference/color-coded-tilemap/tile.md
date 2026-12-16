# Tesela

Una tesela es una imagen que se muestra como una parte rectangular del escenario de juego. El escenario de juego está formado por teselas colocadas en una fila y una columna de un mapa de teselas. El mapa de teselas contiene todas las teselas que se muestran en el escenario.

## El tipo tesela

Una **tesela** es un tipo compuesto que contiene una [imagen](/types/image) y una posición en un mapa de teselas. El escenario de juego tiene una colección de teselas que se añaden al escenario con la función [setTile](/reference/color-coded-tilemap/set-tile). Las teselas también se pueden definir como pared para que los objetos no puedan atravesarlas.

## Definir teselas

Defines teselas en el escenario creando una imagen y asignándole un índice de tesela.

```blocks
scene.setTile(2, img`
a a a a a a a a
a a a a a a a a
a a a a a a a a
a a a a a a a a
a a a a a a a a
a a a a a a a a
a a a a a a a a
a a a a a a a a
`)
scene.setTile(3, img`
b b b b b b b b
b b b b b b b b
b b b b b b b b
b b b b b b b b
b b b b b b b b
b b b b b b b b
b b b b b b b b
b b b b b b b b
`)
```

El escenario guarda las imágenes en una colección de teselas y usa un número de color como índice. Con el índice de tesela, la tesela se coloca en el mapa del escenario actual.

```blocks
scene.setTileMap(img`
2 2 3 3 2 2 3 3 2 2
2 2 3 3 2 2 3 3 2 2
3 3 2 2 3 3 2 2 3 3
3 3 2 2 3 3 2 2 3 3
2 2 3 3 2 2 3 3 2 2
2 2 3 3 2 2 3 3 2 2
3 3 2 2 3 3 2 2 3 3
3 3 2 2 3 3 2 2 3 3
`)
```

El mapa de teselas usa los índices de color de su propia imagen de mapa, pero cuando el escenario se muestra en la pantalla, aparecen las teselas reales de esos índices.

## Obtener teselas

Las teselas del escenario las obtienes con el tipo **tesela**. Accedes a ellas por su posición en el mapa de teselas:

```blocks
let topTile: tiles.Tile = null
topTile = scene.getTile(4, 0)
```

También puedes obtener una lista de todas las teselas del mapa de teselas que tienen el mismo índice de color:

```blocks
let tileList: tiles.Tile[] = []
tileList = scene.getTilesByType(4)
```

## Véase también

[fijar tesela](/reference/color-coded-tilemap/set-tile),
[fijar mapa de teselas](/reference/color-coded-tilemap/set-tile-map),
[obtener tesela](/reference/color-coded-tilemap/get-tile),
[obtener teselas por tipo](/reference/color-coded-tilemap/get-tiles-by-type)

```package
color-coded-tilemap
```
