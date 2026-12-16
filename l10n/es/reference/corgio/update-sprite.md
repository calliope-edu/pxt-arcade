# actualizar objeto

Haz que la imagen del corgi cambie cuando se mueve.

```sig
corgio.create().updateSprite(true)
```

Si está activado, la imagen del objeto corgi cambia al moverse, de modo que parece mirar en la dirección del movimiento.

## Parámetros

* **on**: un valor [booleano](/types/boolean): con `true`, la imagen del objeto corgi cambia cuando se mueve.

## Ejemplo #example

Haz que la imagen del corgi cambie cuando se mueve a la izquierda o a la derecha.

```blocks
let myCorg = corgio.create(SpriteKind.Player, 10, 80)
myCorg.verticalMovement()
myCorg.horizontalMovement()
myCorg.updateSprite()
```

## Véase también #seealso

[movimiento horizontal](/reference/corgio/horizontal-movement), [la cámara sigue](/reference/corgi/camera-follow)

```package
corgio
```