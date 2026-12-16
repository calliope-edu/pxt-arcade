# crear

Crea un objeto corgi para un juego de plataformas.

```sig
corgio.create()
```

## Parámetros

* **kind**: el [tipo](/reference/sprites/sprite/kind) de objeto para el corgi.
* **x**: la posición horizontal inicial del objeto corgi en la pantalla.
* **y**: la posición vertical inicial del objeto corgi en la pantalla.

## Devuelve

* un [objeto](/types/sprite) que representa al nuevo corgi.

## Ejemplo #example

Crea un nuevo corgi en la posición predeterminada de la pantalla y haz que se mueva.

```blocks
let myCorg = corgio.create(SpriteKind.Player)
myCorg.verticalMovement()
myCorg.horizontalMovement()
```

## Véase también #seealso

[crear](/reference/sprites/create)

```package
corgio
```