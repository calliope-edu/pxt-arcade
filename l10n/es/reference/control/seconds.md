# millis

Obtiene el número de segundos que han pasado desde que se encendió la placa o se reinició por última vez.

```sig
control.seconds()
```

## Devuelve

* el [número](/types/number) de segundos desde que se reinició la placa.

## Ejemplo #example

Averigua cuántos días, horas, minutos y segundos lleva funcionando el @boardname@.

```blocks
let seconds = control.seconds()
let mins = seconds / 60
let hours = mins / 60
let days = hours / 24
```

## #seealso
