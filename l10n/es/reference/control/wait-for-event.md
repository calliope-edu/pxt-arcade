# wait For Event

Detiene el código actual y espera a un evento.

```sig
control.waitForEvent(0, 0)
```
Quizá quieras que tu código se pare un rato hasta que ocurra un evento que esperas.
Si quieres que tu código haga una pausa hasta que ocurra un evento conocido, usa un bloque ``||control:esperar evento||``.
Un evento conocido es algo que defines tú y que pasa en la placa o en tu programa.
Un evento tiene un origen y una causa. El origen es de dónde viene el evento, por ejemplo un sensor o
una condición de tu programa. La causa es lo que ha provocado el evento en el origen.

Tú asignas números a los orígenes y a las causas de tus eventos. Estos números los usa [``||control:lanzar evento||``](/reference/control/raise-event) para avisar a tu programa de que acaba de ocurrir un evento.

Por ejemplo, podrías crear un temporizador que lanza un evento cada 100 milisegundos. El número de
origen del temporizador es `6` y el valor de causa es `1`. El programa podría esperar así a uno de los
eventos de tiempo:

```blocks
const myTimer = 6;
const timerTimeout = 1;

control.runInParallel(function() {
    while (true) {
        control.waitMicros(100000)
        control.raiseEvent(myTimer, timerTimeout)
    }
})

control.waitForEvent(myTimer, timerTimeout)
```

## Parámetros

* **id**: el [número](/types/number) de identificación (el origen) de este evento, por ejemplo: `10`.
* **value**: un [número](/types/number) que indica cuál es la causa del evento, por ejemplo: `4`.

## Ejemplo #example

Crea un temporizador que da una señal cada 2 segundos. Espera dos veces y escribe cada vez
en la consola.

```blocks
const myTimer = 6;
const timerTimeout = 1;

control.runInParallel(function() {
    while (true) {
        pause(2000)
        control.raiseEvent(myTimer, timerTimeout)
    }
})

control.waitForEvent(myTimer, timerTimeout)
console.log("Timer timeout")
control.waitForEvent(myTimer, timerTimeout)
console.log("Timer timeout")
```

## Véase también #seealso

[lanzar evento](/reference/control/raise-event), [al evento](/reference/control/on-event)
