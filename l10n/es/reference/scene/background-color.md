# color de fondo

Obtiene el color de fondo de la pantalla.

```sig
scene.backgroundColor()
```

El color de fondo es el color que se pinta detrás de todas las demás imágenes de la pantalla.

### ~ hint

#### Número de color

Hay 16 colores para elegir. Estos colores están definidos en la _paleta_ de colores actual.
La paleta contiene un conjunto de colores, y cada uno tiene un número de índice de `0` a `15`. El índice
también se llama **número de color**. Mientras no se cambie la paleta, contiene por defecto
estos colores:

* `0`: transparente
* `1`: blanco
* `2`: rojo
* `3`: rosa
* `4`: naranja
* `5`: amarillo
* `6`: turquesa
* `7`: verde
* `8`: azul
* `9`: azul claro
* `10`: morado
* `11`: morado claro
* `12`: morado oscuro
* `13`: marrón claro
* `14`: marrón
* `15`: negro

### ~

## Devuelve

* un [número](/types/number): el color fijado como color de fondo de la pantalla.

## Ejemplo #example

Muestra un cuadrado morado en la pantalla. Cada segundo, cambia el color de fondo entre claro y oscuro.

```blocks
let showSquare: Sprite = null
let purpleSquare: Image = null
let toggle = false
toggle = true
purpleSquare = image.create(32, 32)
purpleSquare.fill(11)
showSquare = sprites.create(purpleSquare)
game.onUpdateInterval(1000, function () {
    scene.setBackgroundColor((scene.backgroundColor() + 1) % 2) //toggle between 0 and 1

})
```

## Véase también #seealso

[fijar color de fondo](/reference/scene/set-background-color)
