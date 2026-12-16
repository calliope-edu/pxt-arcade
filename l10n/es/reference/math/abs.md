# abs

El valor absoluto de un número.

```sig
Math.abs(-5);
```

El valor absoluto es el valor de un número sin su *signo* (+ o -). El valor absoluto de -5 es 5 y el valor absoluto de 5 también es 5.

## Parámetros

* **x**: el [número](/types/number) cuyo valor absoluto quieres calcular. Puede ser un número negativo (`-1`), un número positivo (`6`) o `0`.

## Devuelve

* un [número](/types/number) que es el valor absoluto del número en `x`.

## Ejemplo #example

Busca el valor absoluto de `-34`. Haz unas comprobaciones para asegurarte de que el valor absoluto es de verdad `34`. Pon el valor en `0` si la comprobación falla.

```blocks
let pos = Math.abs(-34);
if (pos > 0) {
    if (pos != 34) {
        pos = 0;
    }
} else {
    pos = 0;
}
```
