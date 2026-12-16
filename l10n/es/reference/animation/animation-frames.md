# Cuadros de animación

Una serie de cuadros para una animación.

```sig
animation._animationFrames(null)
```

Los cuadros de una animación se indican como un arreglo de imágenes. Desde el bloque que contiene los cuadros llegas al editor de imágenes, donde puedes crear cuadros nuevos y editar los que ya tiene la animación.

## Parámetros

* **frames**: un arreglo de imágenes que forman la animación.

## Ejemplo #example

Crea una animación de una persona caminando y ejecútala. Haz clic en el bloque con los cuadros de animación para editar la animación. Repite la animación en bucle y
después detenla pulsando el botón **A**.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    animation.stopAnimation(animation.AnimationTypes.All, miSprite)
})
let miSprite: Sprite = null
scene.setBackgroundColor(1)
miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
let walker = animation._animationFrames([img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `])
animation.runImageAnimation(
miSprite,
walker,
500,
true
)
```

## Véase también #seealso

[Ejecutar animación de imágenes](/reference/animation/run-image-animation),
[Ejecutar animación de movimiento](/reference/animation/run-movement-animation)

```package
animation
```