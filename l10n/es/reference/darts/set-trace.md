# mostrar trayectoria

Si está activado, se muestra la trayectoria estimada del lanzamiento de un dardo.

```sig
darts.create().setTrace()
```

Cuando la trayectoria está **activada**, se muestra en la pantalla el camino que seguiría el dardo si se lanzara. La trayectoria depende de las [propiedades](/reference/darts/properties) de fuerza establecidas para el dardo.

## Parámetros

* **on**: un valor [booleano](/type/boolean): con `true` se muestra la trayectoria estimada del dardo al lanzarlo. Con `false` no se muestra la trayectoria.

## Ejemplo

Muestra la trayectoria del dardo con el botón `B`. Ajusta la trayectoria con las flechas para que el dardo dé en el globo al lanzarlo.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    myDart.throwDart()
})
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otroSprite) {
    sprites.destroy(sprite, effects.disintegrate, 500)
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    myDart.setTrace(true)
})
controller.B.onEvent(ControllerButtonEvent.Released, function () {
    myDart.setTrace(false)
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
let balloon = sprites.create(img`
    . . . . . 7 7 . 7 7 . . . . . . 
    . . . . . . 7 7 7 . . . . . . . 
    . . . . 7 7 7 7 7 7 7 . . . . . 
    . . . 7 7 7 7 7 7 7 7 7 7 . . . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . 
    . 7 7 7 7 1 7 7 7 7 7 7 7 7 7 . 
    7 7 7 1 1 1 7 7 7 7 7 7 7 7 7 7 
    7 7 7 1 1 1 7 7 7 7 7 7 7 7 7 7 
    7 7 7 1 1 1 7 7 7 7 7 7 7 7 7 7 
    7 7 7 7 1 1 7 7 7 7 7 7 7 7 7 7 
    . 7 7 7 7 1 7 7 7 7 7 7 7 7 7 . 
    . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . . . 7 7 7 7 7 7 7 7 7 7 . . . 
    . . . . 7 7 7 7 7 7 7 7 . . . . 
    `, SpriteKind.Enemy)
balloon.right = scene.screenWidth()
myDart.controlWithArrowKeys(true)
```

## Véase también

[controlar con las flechas](/reference/darts/control-with-arrow-keys), [propiedades](/reference/darts/properties), [color de la trayectoria](/reference/darts/properties#tracecolor)

```package
darts
```