# pxt-tick-event

## Bloques

Esta extensión añade dos bloques: `key { key } value { value}` y `post tick event`

El primer bloque crea una clave en los datos del tick event; el valor puede ser un número o una cadena de texto.

```blocks
let myTick = tickevent.createKV("tick", "hi!");
```

El segundo bloque envía un tick event formado por una lista de pares `key value`. Se manda al marco superior y se envía como tick event en la página de compartir si el proyecto compartido está marcado como "approved".

```blocks
let myTick = tickevent.createKV("tick", "hi!");
tickevent.post([tickevent.createKV("data", 5), myTick]);
```

Fuente: [microsoft/pxt-tick-event](https://github.com/microsoft/pxt-tick-event/tree/v0.2.0) (v0.2.0)

```package
pxt-tick-event
```
