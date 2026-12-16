# movimiento vertical

Haz que el objeto corgi salte con la flecha hacia arriba.

```sig
corgio.create().verticalMovement()
```

## Parámetros

* **on**: un valor [booleano](/types/boolean): con `true`, el objeto corgi salta hacia arriba con la flecha hacia arriba.

## Ejemplo #example

Crea un nuevo corgi en la posición predeterminada de la pantalla y haz que se mueva.

```blocks
let myCorg = corgio.create(SpriteKind.Player)
myCorg.verticalMovement(true)
myCorg.horizontalMovement(true)
```

## Véase también #seealso

[movimiento horizontal](/reference/corgio/horizontal-movement)

```package
corgio
```