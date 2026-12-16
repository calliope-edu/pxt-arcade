# al dibujar

Dibuja en la pantalla antes de que se dibujen los objetos.

```sig
game.onPaint(function () {
	
})
```

## Parámetros

* **a**: el código que pinta la pantalla antes de que se dibujen los objetos.

## Ejemplo #example

Cambia al azar el color de fondo de la pantalla cada `2` segundos.

```blocks
let bkColor = 0
bkColor = 0
game.onPaint(function () {
    scene.setBackgroundColor(bkColor)
})
game.onUpdateInterval(2000, function () {
    bkColor = Math.randomRange(0, 15)
})
```

## Véase también #seealso

[al actualizar el juego](/reference/game/on-update)