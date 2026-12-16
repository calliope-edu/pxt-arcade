# escoger al azar

Devuelve un valor pseudoaleatorio dentro de un rango de números.

```sig
Math.randomRange(0, 10)
```

## ~ hint

**Obsoleto**

¡Esta API está obsoleta!
Usa en su lugar [randint](/reference/math/randint).

## ~

Devuelve un número pseudoaleatorio en el rango ``[min, max]``, es decir, desde ``min`` (incluido) hasta ``max`` (incluido).

## Parámetros

* **min**: el número pseudoaleatorio más pequeño que se puede devolver.
* **max**: el número pseudoaleatorio más grande que se puede devolver.

## Devuelve

* un [número](types/number) pseudoaleatorio entre ``min`` (incluido) y ``max`` (incluido).

## Ejemplo

Genera un número aleatorio entre `0` y `100`.

```blocks
let centoRandom = Math.randomRange(0, 100);
```

## Véase también

[número aleatorio](/reference/math/random)
