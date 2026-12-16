# Escenario

Fija los fondos y la vista del escenario. Gestiona lo que pasa entre teselas y sprites.

## Ajustes de pantalla

```cards
scene.screenWidth()
scene.screenHeight()
scene.setBackgroundColor(0)
scene.setBackgroundImage(null)
scene.backgroundColor()
scene.backgroundImage()
```

## Teselas y mapas de teselas

```cards
tiles.setTilemap(null)
tiles.setTileAt(tiles.getTileLocation(0, 0), null)
tiles.setWallAt(tiles.getTileLocation(0, 0), false)
tiles.getTileLocation(0, 0)
tiles.getTilesByType(null)
tiles.placeOnTile(null, tiles.getTileLocation(0, 0))
tiles.placeOnRandomTile(null, null)
scene.onOverlapTile(SpriteKind.Player, null, function (sprite, location) {})
scene.onHitWall(SpriteKind.Player, function (sprite, location) { })
tiles.tileAtLocationEquals(tiles.getTileLocation(0, 0), null)
sprites.create(null).isHittingTile(CollisionDirection.Right)
sprites.create(null).tileKindAt(TileDirection.Right, null)
```

## Efectos de pantalla

```cards
effects.confetti.startScreenEffect()
effects.confetti.endScreenEffect()
```

## Vista de cámara

```cards
scene.cameraFollowSprite(null)
scene.centerCameraAt(0, 0)
scene.cameraShake(4,500)
```

## Véase también

[anchura de pantalla](/reference/scene/screen-width),
[altura de pantalla](/reference/scene/screen-height),
[fijar color de fondo](/reference/scene/set-background-color),
[fijar imagen de fondo](/reference/scene/set-background-image),
[color de fondo](/reference/scene/background-color),
[imagen de fondo](/reference/scene/background-image),
[fijar mapa de teselas](/reference/scene/set-tilemap),
[fijar tesela en](/reference/scene/set-tile-at),
[fijar pared en](/reference/scene/set-wall-at),
[obtener posición de tesela](/reference/scene/get-tile-location),
[obtener teselas por tipo](/reference/scene/get-tiles-by-type),
[colocar sobre tesela](/reference/scene/place-on-tile,)
[colocar sobre tesela aleatoria](/reference/scene/place-on-random-tile),
[cuando se superpone con tesela](/reference/scene/on-overlap-tile),
[cuando golpea la pared](/reference/scene/on-hit-wall),
[tesela en posición es](/reference/scene/tile-at-location-equals),
[toca tesela](/reference/sprites/sprite-is-hittint-tile),
[tipo de tesela en](/reference/sprites/sprite/tile-kind-at),
[iniciar efecto de pantalla](/reference/scene/start-screen-effect),
[terminar efecto de pantalla](/reference/scene/end-screen-effect),
[cámara sigue al objeto](/reference/scene/camera-follow-sprite),
[centrar la cámara en](/reference/scene/center-camera-at),
[sacudir la cámara](/reference/scene/camera-shake)
