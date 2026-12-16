# on Event

Ejecuta código cuando ocurre un evento registrado.

```sig
control.onEvent(0, 0, () => {})
```
En lugar de esperar en un bucle del programa principal, un bloque de evento es una
buena forma de hacer que otro código reaccione a algo que pasa con la placa o
en tu programa.

Funciona así: el código de otra parte del programa decide anunciar
que acaba de pasar algo especial o importante. Para ello _lanza_ un _evento_.
Otro código se pone en un bloque ``||control:al evento||``. El bloque ``||control:al evento||`` se _registra_
para ejecutarse cuando se _lanza_ un evento que coincide.

Tu programa decide qué es un evento y lo hace oficial _registrando_ el evento junto con
un número de identificación de origen (ID), **src**. El ID de **src** indica qué **_cosa_** lanza el evento,
por ejemplo un sensor o un periodo de tiempo especial que ya ha terminado. El **value** dice cuál es la causa del
evento.

### ¿Por qué usar eventos?

Si quieres ejecutar código en cuanto cambia un estado, podrías hacerlo así
en la parte principal del programa:

```blocks
let nowStatus = false
control.runInParallel(() => {
    control.waitMicros(10000)
    nowStatus = true
})

let lastStatus = nowStatus;
while(lastStatus == nowStatus) {
    control.waitMicros(1000)
}
```
El bucle [``||loops:while||``](/blocks/loops/while) comprueba si `nowStatus` cambia. El problema es que tu programa
se queda atascado en el bucle hasta que `nowStatus` cambia, y hasta entonces no puede hacer nada más.

Pero podemos cambiar el programa para que use un evento en lugar de esperar en un bucle. Vamos a registrar un evento
y darle un identificador de origen, es decir, **src**, de `15` y un **value** de causa de `1`:

```blocks
let because = 0;
control.runInParallel(() => {
    control.waitMicros(100000)
    control.raiseEvent(15, 1)
})

control.onEvent(15, 1, () => {
    because = 1;
})
```

Así ves que el programa ha registrado un evento conocido como `15`, `1`. El origen es `15` y la
causa del evento es `1`. ¿Por qué estos números? Imagina que has conectado un sensor de humedad a
tu placa. Podrías decirle a tu programa que cualquier evento del origen `15` se refiere a tu sensor. Y puedes decidir que la causa `1` significa que está demasiado seco.

## Parámetros

* **src**: el [número](/types/number) de identificación (el origen) de este evento, por ejemplo: `10`.
* **value**: un [número](/types/number) que indica cuál es la causa del evento, por ejemplo: `4`.
* **handler**: el código que se ejecuta cuando ocurre el evento.

## Ejemplo #example

Registra dos eventos del origen `22`. Escribe en la consola cuando
se _lancen_ los eventos `0` y `1`.

```blocks
const myNotify = 22

control.runInParallel(function() {
    for (let i = 0; i < 2; i++) {
        pause(1000)
    control.raiseEvent(myNotify, i)
    }
})

control.onEvent(myNotify, 0, () => {
    console.logValue("myNotify", 0)
})

control.onEvent(myNotify, 1, () => {
    console.logValue("myNotify", 1)
})
```

## Véase también ##seealso

[lanzar evento](/reference/control/raise-event)
