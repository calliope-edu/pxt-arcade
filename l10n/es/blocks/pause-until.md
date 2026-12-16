# pausar hasta

Pausa la parte actual del programa hasta que una condición se cumpla.

```sig
pauseUntil(() => true)
```

A veces, en una parte del programa tienes que esperar a que pase algo en otro sitio del programa. Para eso, pausas hasta que una condición en otro lugar sea ``true``. Esa condición puede ser un valor que pones en un bloque de evento, o una función que devuelve un [valor booleano](/types/boolean).

## Parámetros

* **condition**: una condición [booleana](/types/boolean) que hace que el programa continúe en cuanto sea ``true``.
* **timeOut**: un parámetro opcional, un [número](/types/number) que indica cuántos milisegundos se espera a que **condition** sea ``true``. La pausa termina cuando pasa ese tiempo, aunque **condition** siga siendo ``false``.

## ~hint

El código de los **eventos** o de los bloques **runInParallel** sigue ejecutándose mientras la parte actual de tu programa está en pausa.

## ~

## Ejemplos #example

### Temporizador en un bloque paralelo #ex1

Crea un temporizador de `5` segundos contando el tiempo en una parte del código que se ejecuta en paralelo.

```blocks
let msecs = 0
control.runInParallel(function () {
    while (true) {
        control.waitMicros(1000)
        msecs += 1
    }
})
pauseUntil(() => msecs > 5000)
```

### Temporizador en una función booleana #ex2

Espera a una función temporizador de cinco segundos.

```typescript
function waitFiveSeconds() : boolean {
    for (let i = 0; i < 5000; i++) {
        control.waitMicros(1000)
    }
    return true
}
pauseUntil(() => waitFiveSeconds())
```

## #seealso
