# dy

Indica cuánto movimiento vertical hay cuando se pulsa el botón arriba o abajo.

```sig
controller.dy(0)
```

Si controlas la posición de un objeto con los botones, puedes decidir cuánto cambia la posición cuando se pulsa un botón. Esto se hace con _pasos_. Mientras un botón de dirección esté pulsado, el valor de movimiento devuelto depende de si el botón está pulsado y durante cuánto tiempo, y del tamaño de paso indicado. Para un movimiento rápido, usa un tamaño de paso mayor.

Cuando se pulsa el botón ``arriba``, el valor de movimiento es negativo. Cuando se pulsa el botón ``abajo``, el valor de movimiento es positivo. Puedes usar estos valores para actualizar la posición de un objeto. El valor del paso suele ser un número positivo. Si quieres invertir las direcciones de los botones, puedes usar un valor de paso negativo.

## Parámetros

* **step**: el movimiento vertical que se asigna a una dirección cada vez que se detecta que se pulsa un botón.

## Devuelve

* un [número](/types/number) que indica el movimiento hacia arriba o hacia abajo de un botón pulsado.

## Ejemplo #example

Mueve el objeto ``cosmo`` por la pantalla con los botones de dirección del control.

### Un jugador

```blocks
const cosmo = sprites.create(img`
....aaaaa
...aaaaaaa
aaaaaaaaaaaaa
...aaaaaaa
....aaaaa
.....a.a
....a...a
`)
game.onUpdate(function () {
    cosmo.x += controller.dx(100)
    cosmo.y += controller.dy(80)
})
```

### Multijugador

```blocks
const cosmo = sprites.create(img`
....aaaaa
...aaaaaaa
aaaaaaaaaaaaa
...aaaaaaa
....aaaaa
.....a.a
....a...a
`)
game.onUpdate(function () {
    cosmo.x += controller.player2.dx(100)
    cosmo.y += controller.player2.dy(80)
})
```

## Véase también #seealso

[dx](/reference/controller/dx),
[controlar objeto](/reference/controller/control-sprite)
