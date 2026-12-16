# fijar tesela

Añade una tesela de imagen a las teselas del escenario.

```sig
scene.setTile(0, null)
```

Una tesela es una [imagen](/types/image) que se añade al escenario para usarla en el mapa de teselas del escenario. Con las teselas, el escenario puede mostrar la misma imagen varias veces en distintos lugares.

Las teselas reciben un _número de índice_ que corresponde a un número de color en las imágenes. El número de índice se pone en un lugar de la imagen del mapa de teselas.

```block
scene.setTile(3, img`8`)
```

El bloque de arriba usa el número de color `3` como índice para una tesela de imagen de un solo color. Esta tesela se muestra en el escenario poniendo el valor `3` en cada lugar del mapa de teselas donde quieras que aparezca.

```blocks
scene.setTileMap(img`
. . . .
. 3 3 .
6 3 3 6
9 9 9 9
`)
```

La tesela con el índice `3` se pone en cuatro lugares del centro del mapa y aparece en esa parte del escenario. Los demás números del mapa representan otras teselas del escenario. Si no hay ninguna tesela definida para un número de color, en esa posición se muestra el propio color.

## Parámetros

* **index**: el número de color que identifica esta tesela.
* **img**: la imagen que se usa para la tesela.
* **collisions**: un valor [booleano](/types/boolean) opcional que permite colisiones con la tesela. Con `true`, un objeto choca con la tesela. Con `false`, los objetos la atraviesan. El valor por defecto es `false`.

## Ejemplo #example

Define dos teselas en el escenario y ponlas en el mapa de teselas.

```blocks
let solidTile = image.create(7, 7)
solidTile.fill(7)
scene.setTile(1, solidTile)
scene.setTile(2, img`
9 9 9 9 9 9 9
9 4 . . . 4 9
9 . 4 . 4 . 9
9 . . 4 . . 9
9 . 4 . 4 . 9
9 4 . . . 4 9
9 9 9 9 9 9 9
`)
scene.setTileMap(img`
1 1 1 1 1 1
1 2 2 2 2 1
1 2 2 2 2 1
1 1 1 1 1 1
`)
```

## Véase también #seealso

[mapa de teselas](/reference/color-coded-tilemap/tile-map), [fijar mapa de teselas](/reference/color-coded-tilemap/set-tile-map)

```package
color-coded-tilemap
```