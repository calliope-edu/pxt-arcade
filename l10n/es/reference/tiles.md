# Teselas

Coloca teselas y cambia sus ajustes.

```cards
tiles.getTileLocation(0, 0)
tiles.getTilesByType(0)
scene.onHitWall(0, 0, function (sprite) {
	
})
scene.onOverlapTile(0, 0, function (sprite) {
	
})
tiles.getTileLocation(0, 0).place(null)
tiles.setTileAt(null, 0)
tiles.setWallAt(null, false)
tiles.placeOnRandomTile(null, 0)
```

## Véase también

[fijar tesela en](/reference/tiles/set-tile-at),
[fijar pared en](/reference/tiles/set-wall-at),
[obtener posición de tesela](/reference/tiles/get-tile-locatioin),
[obtener teselas por tipo](/reference/tiles/get-tiles-by-type),
[colocar](/reference/tiles/place),
[colocar en tesela aleatoria](/reference/tiles/place-on-random-tile),
[cuando golpea la pared](/reference/scene/on-hit-wall),
[cuando se superpone con tesela](/reference/scene/on-overlap-tile)
