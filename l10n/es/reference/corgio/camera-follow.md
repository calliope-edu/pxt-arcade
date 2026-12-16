# la cámara sigue

Haz que la cámara del escenario siga al objeto corgi.

```sig
corgio.create().cameraFollow(true)
```

## Parámetros

* **on**: un valor [booleano](/types/boolean): con `true`, la cámara del escenario sigue al objeto corgi.

## Ejemplo #example

Haz que la vista de la cámara del escenario siga al corgi.

```blocks
let myCorg = corgio.create(SpriteKind.Player, 10, 80)
myCorg.verticalMovement()
myCorg.horizontalMovement()
myCorg.cameraFollow()
```

## Véase también #seealso

[movimiento horizontal](/reference/corgio/horizontal-movement), [movimiento vertical](/reference/corgio/vertical-movement)

```package
corgio
```