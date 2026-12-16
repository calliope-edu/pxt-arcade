# fijar mapa de teselas

Coloca teselas de imagen formando un patrón en el escenario.

```sig
scene.setTileMap(null)
```

Tu escenario de juego contiene un [mapa de teselas](/reference/color-coded-tilemap/tile-map). Un mapa de teselas es una disposición (un patrón) de teselas de imagen que llenan una parte del escenario. Al principio, el escenario tiene un mapa de teselas vacío y no se muestra ningún patrón de teselas. Para construir tu escenario, tienes que crear algunas teselas, añadirlas al escenario y luego decirle al escenario dónde se colocan las teselas.

El mapa de teselas usa una imagen como plantilla para colocar las teselas en el escenario. Los números de color de la imagen son identificadores (un índice) de teselas de imagen que se han añadido al escenario. Los índices de las teselas se colocan en distintos lugares del mapa para decidir qué se muestra en el escenario. Si no hay ninguna tesela definida con un índice que coincida con un número de color del mapa, el escenario se rellena en esa posición con el color real de ese número.

Las teselas se colocan en el escenario según su posición en el mapa. Aquí tienes una tesela de un solo color con el índice `3`:

```block
scene.setTile(3, img`7`)
```

Cuatro de estas teselas se ponen en el centro del mapa, usando el número de color como índice correspondiente:

```typescript
scene.setTileMap(img`
. a . 9
. 3 3 2
2 3 3 .
9 . a .
`)
```

Así, en ese lugar del escenario no se muestra el color `3`, sino la imagen de la tesela asignada al índice `3`.

## Parámetros

* **map**: una [imagen](/types/image) cuyos píxeles contienen los índices de las imágenes de tesela que se muestran en el escenario.

## Ejemplo #example

### Mapa de tablero de ajedrez #ex1

Crea un pequeño mapa de teselas a cuadros con dos teselas de un solo color.

```blocks
scene.setTile(1, img`
d d
d d
`)
scene.setTile(2, img`
a a
a a
`)
scene.setTileMap(img`
1 2
2 1
`)
```
### Números de color sin tesela #ex2

Crea un mapa de teselas con números de color sin tesela correspondiente y con teselas de distintos tamaños.

```blocks
scene.setTile(1, img`
d d d d
d d b b
d d b b
b b b b
`)
scene.setTile(2, img`
a a
a a
`)
scene.setTileMap(img`
1 2 7
2 1 7
7 7 7
`)
```

## Véase también #seealso

[mapa de teselas](/reference/color-coded-tilemap/tile-map),
[fijar tesela](/reference/color-coded-tilemap/set-tile)

```package
color-coded-tilemap
```