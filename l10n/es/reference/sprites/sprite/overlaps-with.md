# se superpone con

Comprueba si este objeto se superpone con otro objeto.

```sig
sprites.create(null).overlapsWith(null)
```

La superposición de dos objetos se detecta cuando el primer píxel no transparente de la imagen del primer objeto se superpone con el primer píxel no transparente del segundo objeto. Si un objeto tiene activado el indicador ``ghost``, no se nota ninguna superposición con otro objeto. Además, la superposición también ocurre aunque los valores **Z** de los objetos sean distintos.

## Parámetros

* **other**: el otro objeto con el que se comprueba si este objeto se superpone.

## Devuelve

* un valor [booleano](/types/boolean) que es ``true`` si el otro objeto se superpone con este objeto.

## Ejemplo #example

Envía un cuadrado azul hacia un cuadrado rojo. Mientras el cuadrado rojo se superponga con el cuadrado azul, cambia al azar el color del cuadrado «rojo» por otro color.

```blocks
let redBox: Image = null
let blueBox: Image = null
let blueBoxStay: Sprite = null
let redBoxStay: Sprite = null
blueBox = image.create(32, 32)
blueBox.fill(4)
redBox = image.create(32, 32)
redBox.fill(10)
blueBoxStay = sprites.create(blueBox)
redBoxStay = sprites.create(redBox)
blueBoxStay.x = 0
blueBoxStay.vx = 10
game.onUpdateInterval(100, function () {
    if (redBoxStay.overlapsWith(blueBoxStay)) {
        redBox.fill(Math.randomRange(1, 15))
    }
})
```

## Véase también #seealso

[al superponerse](/reference/sprites/on-overlap)
