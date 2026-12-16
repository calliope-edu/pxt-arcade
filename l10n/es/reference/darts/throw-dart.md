# lanzar dardo

Pone en movimiento un dardo.

```sig
darts.create().throwDart()
```

El dardo empieza a moverse. Su trayectoria depende de las [propiedades](/reference/darts/properties) de fuerza establecidas.

## Ejemplo

Crea un dardo en la pantalla y lánzalo cuando se pulse el botón `A`.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    myDart.throwDart()
})
let myDart: Dart = null
myDart = darts.create(img`
    . . 8 . . . . . . . . . . . . . 
    8 . . 8 . . . . . . . . . . . . 
    . 8 . . 8 . . . . . . . 8 8 8 . 
    3 3 3 3 3 3 3 3 3 3 3 3 3 8 8 8 
    3 3 3 3 3 3 3 3 3 3 3 3 3 8 8 8 
    . 8 . . 8 . . . . . . . 8 8 8 . 
    8 . . 8 . . . . . . . . . . . . 
    . . 8 . . . . . . . . . . . . . 
    `, SpriteKind.Player, 10, 50)
```

## Véase también

[detener dardo](/reference/darts/stop-dart), [propiedades](/reference/darts/properties)

```package
darts
```