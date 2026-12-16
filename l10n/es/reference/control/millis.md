# millis

Obtiene el número de milisegundos que han pasado desde que se encendió la placa.

```sig
control.millis()
```

## Devuelve

* el [número](/types/number) de milisegundos desde que se encendió la placa.

## Ejemplo #example

Averigua cuántos días, horas, minutos y segundos lleva funcionando el @boardname@.

```blocks
let msecs = control.millis()
let seconds = msecs / 1000
let mins = seconds / 60
let hours = mins / 60
let days = hours / 24
```

## #seealso
