# crear

Crea un objeto dardo en una posición de la pantalla.

```sig
darts.create(img``, SpriteKind.Player)
```

Un dardo es un objeto parecido a un [proyectil](/reference/sprites/create-projectile-from-side), pero con acciones especiales que controlan su movimiento para simular las fuerzas que actúan sobre un objeto lanzado. Tú eliges la imagen del dardo y le das un [tipo](/reference/sprites/sprite/kind) de objeto.

# Parámetros

* **img**: una imagen para el objeto dardo.
* **kind**: un [tipo](/reference/sprites/sprite/kind) de objeto para el objeto dardo.
* **x**: una posición horizontal inicial opcional del dardo en la pantalla.
* **y**: una posición vertical inicial opcional del dardo en la pantalla.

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
    `, SpriteKind.Player)
myDart.pow = 75
```

## Véase también

[propiedades](/reference/darts/properties)

```package
darts
```