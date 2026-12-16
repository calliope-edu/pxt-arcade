# wait Micros

Hace que la parte del programa que se está ejecutando espere un número de microsegundos.

```sig
control.waitMicros(10)
```
El código del bloque actual, por ejemplo ``||al iniciar||``, ``||control:ejecutar en paralelo||`` o
``||control:al evento||``, espera un tiempo determinado. El tiempo se indica en microsegundos (millonésimas de segundo).

## Parámetros

* **micros**: el [número](/types/number) de microsegundos que debe esperar este bloque de código.

## Ejemplo #example

Enciende un sensor cuya señal de control está conectada al pin `D4`. Espera `20` microsegundos
para que el sensor pueda medir algo y luego lee el valor del sensor en el pin `A4`.

```blocks
pins.D4.digitalWrite(true)
control.waitMicros(20)
let temperature = pins.A4.analogRead()
```

## #seealso
