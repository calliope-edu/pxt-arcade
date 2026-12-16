# constante

Un valor de una constante matemática muy usada.

```sig
Math._constant(Math.PI)
```

Hay varios valores constantes que son importantes para los cálculos en ciencias y tecnología. El bloque ``||math.constant||`` te ofrece varios de ellos para que los uses en tus fórmulas y expresiones matemáticas.

## π

El valor de pi (π), la relación entre la circunferencia de un círculo y su diámetro.

```block
Math._constant(Math.PI)
```

### Ejemplo

Calcula el área de un círculo de radio `4`.

```block
let circle_area = Math.PI * 4**2
```

## e

El número de Euler (e), la base del logaritmo natural y de la función exponencial.

```block
Math._constant(Math.E)
```

### Ejemplo

Calcula el periodo de semidesintegración en años del carbono 14 radiactivo.

```block
let time = 0
let decay = 0.000121
let carbon14 = 1
while (carbon14 > 0.5) {
    carbon14 = Math.E ** (-1 * decay * time)
    time += 1
}
```

## ln(2)

Logaritmo natural de 2.

```block
Math._constant(Math.LN2)
```

### Ejemplo

Averigua cuántos años se tarda en duplicar un dinero invertido con un interés continuo del 5 %.

```block
let years = Math.LN2 / 0.05
```

## ln(10)

Logaritmo natural de 10.

```block
Math._constant(Math.LN10)
```

### Ejemplo

¿Cuántos días tardan las bacterias de un cultivo en llegar a 10 veces la cantidad inicial si su número se duplica cada día?

```block
let days = Math.LN10
```

## log₂(e)

Conversión de un logaritmo natural a un logaritmo en base 2.

```block
Math._constant(Math.LOG2E)
```

La constante log₂(e) es igual a ln(e) / ln(2), que también es 1 / ln(2).

## log₁₀(e)

Conversión de un logaritmo natural a un logaritmo en base 10.

```block
Math._constant(Math.LOG10E)
```

La constante log₁₀(e) es igual a ln(e) / ln(10), que también es 1 / ln(10).

## √½

La raíz cuadrada de un medio (1/2).

```block
Math._constant(Math.SQRT1_2)
```

### Ejemplo

Calcula la longitud del lado de un cuadrado cuya diagonal mide 9.

```block
let side = 9 * Math.SQRT1_2
```

## √2

La raíz cuadrada de 2.

```block
Math._constant(Math.SQRT2)
```

### Ejemplo

Averigua cuánto más corto es el camino cruzando en diagonal un aparcamiento cuadrado en una esquina que ir por la acera de los lados. Cada lado del aparcamiento mide 50 metros.

```block
let walk_diff = 2 * 50 - 50 * Math.SQRT2
```
