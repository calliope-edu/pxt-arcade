# controlar con las flechas

Si está activado, ajustas las propiedades de fuerza del lanzamiento de un dardo con las flechas.

```sig
darts.create().controlWithArrowKeys()
```

Para ajustar las propiedades de fuerza de un dardo durante el juego, puedes cambiarlas con las flechas.

El [ángulo](/reference/darts/properties#angle) del lanzamiento se controla con las flechas izquierda y derecha. La flecha derecha aumenta el ángulo y la flecha izquierda lo reduce.

La [fuerza](/reference/darts/properties#pow) del lanzamiento se controla con las flechas arriba y abajo. La flecha arriba aumenta la fuerza y la flecha abajo la reduce.

## Parámetros

* **on**: un valor [booleano](/types/boolean): con `true` puedes cambiar las propiedades de fuerza del dardo con las flechas. Con `false`, las fuerzas solo se establecen mediante [propiedades](/reference/darts/properties) en el programa.

## Ejemplo

Crea un dardo y lánzalo con el botón `A`. Permite ajustar la trayectoria con las flechas.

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
    `, SpriteKind.Player)
myDart.controlWithArrowKeys()
```

## Véase también

[propiedades](/reference/darts/properties)

```package
darts
```