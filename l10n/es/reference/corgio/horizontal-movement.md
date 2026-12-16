# movimiento horizontal

Activa el movimiento horizontal del corgi con las flechas izquierda y derecha.

```sig
corgio.create().horizontalMovement()
```

## Parámetros

* **on**: un valor [booleano](/types/boolean): con `true`, el objeto corgi se mueve en horizontal con las flechas izquierda y derecha.

## Ejemplo #example

Crea un nuevo corgi en la posición predeterminada de la pantalla y haz que se mueva.

```blocks
let myCorg = corgio.create(SpriteKind.Player)
myCorg.verticalMovement(true)
myCorg.horizontalMovement(true)
```

## Véase también #seealso

[movimiento vertical](/reference/corgio/vertical-movement), [la cámara sigue](/reference/corgio/camera-follow)

```package
corgio
```