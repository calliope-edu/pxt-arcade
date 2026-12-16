# assert

Muestra un número de error y detiene el programa si la condición de la aserción es falsa.

```sig
control.assert(false, 0)
```

Puedes hacer que tu programa se pare en un bloque assert si una condición que compruebas es falsa. El número de error del assert se escribe en el puerto serie junto con un mensaje de error.

## Parámetros

* **cond**: un valor [booleano](/types/boolean) en el que verdadero significa que todo va bien y falso significa: ¡detén el programa!
* **code**: un [número](/types/number) de error que asignas a una situación de error de tu programa.

## Ejemplo #example

Detén el programa si un sensor conectado al pin `A0` envía una señal baja (`0`).

```blocks
forever(function () {
    control.assert((pins.A0.digitalRead() == 1), 15)
    pause(1000)
})
```

## Véase también #seealso

[panic](/reference/control/panic)

```package
base
```
