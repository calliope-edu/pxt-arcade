# random int

Devuelve un valor pseudoaleatorio dentro de un rango de números.

```sig
randint(0, 10)
```

Devuelve un número pseudoaleatorio en el rango `[min, max]`, es decir, desde `min` (incluido) hasta `max` (incluido).

### ~ hint

#### ¿Qué es pseudoaleatorio?

Los números aleatorios que se generan en una computadora a menudo se llaman _números pseudoaleatorios_. Esto es porque el método para crear el número se basa en un valor inicial que el propio computadora obtiene. La fórmula del número aleatorio puede hacer muchas operaciones matemáticas con un valor sacado de un temporizador o de otra entrada. El número "aleatorio" resultante no se considera del todo aleatorio, porque empezó con un valor inicial y una serie de operaciones que se pueden repetir. Por eso es un número pseudoaleatorio.

### ~

## Parámetros

* **min**: el número pseudoaleatorio más pequeño que se puede devolver.
* **max**: el número pseudoaleatorio más grande que se puede devolver.

## Devuelve

* un [número](types/number) pseudoaleatorio entre `min` (incluido) y `max` (incluido).

## Ejemplo

Genera un número aleatorio entre `0` y `100`.

```blocks
let centoRandom = randint(0, 100);
```

## Véase también

[random](/reference/math/random)
