# fijar permanecer en pantalla

Haz que un objeto se quede siempre en la zona visible de la pantalla.

```sig
sprites.create(null).setStayInScreen(false)
```

Puedes hacer que tu objeto se quede siempre en la zona visible de la pantalla. Así se activa una [bandera](/reference/sprites/sprite/set-flag#stay-in-screen) del objeto que lo mantiene en la pantalla, aunque su posición o su movimiento lo sacaran de la zona visible.

## Parámetros

* **on**: un valor [booleano](/types/boolean) para fijar la bandera ``stay in screen`` del objeto. Un valor ``true`` significa **ACTIVADO** y un valor ``false`` significa **DESACTIVADO**.

## Ejemplo

Haz que un objeto aparezca en la pantalla, aunque su posición inicial está fuera de ella y su movimiento lo llevaría más allá del borde.

```blocks
let miSprite = sprites.create(img`
    . . . . . 2 2 2 2 2 2 . . . . . 
    . . . 2 2 2 2 2 2 2 2 2 2 . . . 
    . . 2 2 2 2 2 2 2 2 2 2 2 2 . . 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    . . 2 2 2 2 2 2 2 2 2 2 2 2 . . 
    . . . 2 2 2 2 2 2 2 2 2 2 . . . 
    . . . . . 2 2 2 2 2 2 . . . . . 
    `, SpriteKind.Player)
miSprite.setFlag(SpriteFlag.StayInScreen, true)
pause(500)
miSprite.left = -20
miSprite.top = -50
pause(500)
miSprite.vx = 30
```

## Véase también

[fijar bandera](/reference/sprites/sprite/set-flag), [fijar rebotar en la pared](/reference/sprites/sprite/set-bounce-on-wall)