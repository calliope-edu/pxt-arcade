# Mapa de teselas

Tu escenario de juego contiene un mapa de teselas. Un mapa de teselas es una disposición (un patrón) de teselas de imagen que llenan una parte o todo el escenario. Al principio, el escenario tiene un mapa de teselas vacío y no se muestra ningún patrón de teselas. Para construir tu escenario, tienes que crear algunas teselas, añadirlas al escenario y luego decirle al escenario dónde se colocan las teselas.

## Teselas

Una tesela es una imagen que se usa como parte de un mapa de teselas. Con las teselas, el escenario puede mostrar la misma imagen repetida en distintos lugares.

```block
scene.setTile(1, img`
d d
d d
`)
scene.setTile(4, img`
5 c 5 c 5 c
c 5 c 5 5 5
5 5 5 c 5 c
c 5 c 5 c 5
5 c 5 5 5 c
c 5 c 5 c 5
`)
```

Las teselas usan un número de color como identificador (índice). Para poner una tesela en el escenario, este número se pone en un lugar del mapa de teselas. Aquí, el número de color `1` identifica una tesela de un solo color.

```typescript
scene.setTile(1, img`
d d
d d
`)
```
### Tamaños de las teselas

Las teselas pueden tener cualquier tamaño, y no hace falta que todas tengan el mismo. Puede que el escenario muestre las teselas de distintos tamaños con medidas ajustadas para que mantengan en el escenario la disposición del mapa.

### Colisiones de objetos

Una tesela tiene una propiedad especial: puede provocar una _colisión_ con un objeto. Si un objeto se mueve y toca una tesela que has definido para colisiones, la tesela puede pararlo o desviarlo para que no la atraviese. Activa las colisiones con ``on`` para bloquear los objetos.

```block
scene.setTile(6, img`8`, true)
```

## Mapa de teselas del escenario

El mapa de teselas es un plano de dónde se colocan ciertas teselas. El mapa tiene filas y columnas que contienen un índice de tesela en cada lugar. En realidad, el mapa de teselas es una imagen en la que los números de color de las posiciones de los píxeles no son píxeles, sino índices de teselas.

¿Cómo funciona? Para averiguarlo, vamos a crear dos teselas pequeñas y añadirlas al escenario.

```block
scene.setTile(1, img`
d d
d d
`)
scene.setTile(2, img`
a a
a a
`)
```

Ahora creamos un mapa para formar un patrón con las teselas.

```block
scene.setTileMap(img`
1 2
2 1
`)
```

Ves que los números de color del mapa coinciden con los números de color de las teselas. Las teselas `1` y `2` están colocadas en el mapa como un tablero de ajedrez. Juntos, los bloques del código quedan así:

```typescript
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

Después de fijar el mapa de teselas, el patrón aparece en el escenario.

```sim
let tile2: Image = null
let tile1: Image = null
tile1 = image.create(32, 32)
tile1.fill(13)
tile2 = image.create(32, 32)
tile2.fill(10)
scene.setTile(1, tile1)
scene.setTile(2, tile2)
scene.setTileMap(img`
1 1 2 2 
1 1 2 2
2 2 1 1
2 2 1 1
`)
```

### Números de color sin tesela

Si el mapa de teselas contiene números de color que no coinciden con ninguna tesela del escenario, el número de color no se usa como índice, sino solo como color de relleno. La zona de la tesela simplemente se rellena con el color de ese número.

```block
scene.setTileMap(img`
7 7 7 7
7 1 2 7
7 2 1 7
7 7 7 7
`)
```

La imagen del mapa con el número de color `7` sin tesela correspondiente se ve así:

```typescript
scene.setTileMap(img`
7 7 7 7
7 1 2 7
7 2 1 7
7 7 7 7
`)
```

### Teselas de distintos tamaños

Si el mapa de teselas contiene teselas de distintos tamaños, puede que el escenario ajuste el tamaño de las teselas al mostrarlas para que encajen. Si hace falta, las teselas más grandes se tapan en parte o se reducen para que quepan junto a las más pequeñas.

Si mezclas estos dos tamaños de tesela en el mapa:

```typescript
scene.setTile(1, img`
d d
d d
`)
scene.setTile(2, img`
4 4 4 4
4 4 4 4
4 4 4 4
4 4 4 4
`)
scene.setTileMap(img`
1 2
2 1
`)
```

el escenario los muestra así:

```sim
let tile1 = image.create(32, 32)
tile1.fill(13)
let tile2 = image.create(64, 64)
tile2.fill(4)
scene.setTile(1, tile1)
scene.setTile(2, tile2)
scene.setTileMap(img`
1 2
2 1
`)
```

## Véase también #seealso

[fijar tesela](/reference/color-coded-tilemap/set-tile),
[fijar mapa de teselas](/reference/color-coded-tilemap/set-tile-map)

```package
color-coded-tilemap
```