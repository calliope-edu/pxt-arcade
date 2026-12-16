# panic

Muestra un número de error y detiene el programa.

```sig
control.panic(0)
```

Si tu placa tiene alguna forma de mostrar información de errores, ``||panic||``
la usa para mostrar números de error.

Tu programa se detiene cuando usas ``||panic||``. Úsalo cuando creas que ha pasado algo tan grave
que tu programa ya no puede funcionar bien.

## Parámetros

* **code**: un [número](/types/number) de error que asignas a una situación de error de tu programa.

## Ejemplo #example

Envía un error propio «código rojo» a la pantalla de errores si la entrada del pin `A0`
es menor que `10`.

```blocks
let codeRed = 1
let codeBlue = 2

if (pins.A0.analogRead() < 10) {
    control.panic(codeRed)
}
```

## Véase también #seealso

[assert](/reference/control/assert)

[Códigos de error](/device/error-codes)
