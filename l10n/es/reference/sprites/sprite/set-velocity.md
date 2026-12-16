# fijar velocidad

Fija la velocidad horizontal y vertical de un objeto.

```sig
sprites.create(null).setVelocity(0, 0)
```

Los objetos que no son proyectiles se crean sin movimiento. Cada objeto tiene las propiedades `vx` y `vy`, que son su velocidad horizontal y vertical.
Puedes fijar las dos velocidades a la vez para que un objeto se mueva en cualquier dirección.

## Parámetros

* **vx**: la nueva velocidad horizontal del objeto.
* **vy**: la nueva velocidad vertical del objeto.

## Ejemplo #example

Crea un objeto que rebote en los bordes de la pantalla. Pon las velocidades **vx** y **vy**
en `50`.

```blocks
let miSprite = sprites.create(img`
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
7 7 2 2 2 2 2 2 2 2 2 2 2 2 7 7 
7 5 7 2 2 2 2 2 2 2 2 2 2 7 4 7 
7 5 5 7 2 2 2 2 2 2 2 2 7 4 4 7 
7 5 5 5 7 2 2 2 2 2 2 7 4 4 4 7 
7 5 5 5 5 7 2 2 2 2 7 4 4 4 4 7 
7 5 5 5 5 5 7 2 2 7 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 7 8 8 7 4 4 4 4 4 7 
7 5 5 5 5 7 8 8 8 8 7 4 4 4 4 7 
7 5 5 5 7 8 8 8 8 8 8 7 4 4 4 7 
7 5 5 7 8 8 8 8 8 8 8 8 7 4 4 7 
7 5 7 8 8 8 8 8 8 8 8 8 8 7 4 7 
7 7 8 8 8 8 8 8 8 8 8 8 8 8 7 7 
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
`, SpriteKind.Player)
miSprite.setFlag(SpriteFlag.BounceOnWall, true)
miSprite.setVelocity(50, 50)
```

## Véase también #seealso

[vx](/reference/sprites/sprite/vx),
[vy](/reference/sprites/sprite/vy)
