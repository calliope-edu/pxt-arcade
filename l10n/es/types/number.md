# Número

Un valor numérico.

### @parent blocks/language

Un *número* es un valor numérico que es un número entero o un número racional. Los números se guardan en varios bytes en formato de _coma flotante_. Así también se pueden hacer cálculos exactos con números que tienen parte decimal.

Algunos ejemplos de distintas clases de valores numéricos:

| Número | Clase de valor |
| - | - |
| 67  | número entero positivo |
| -345 | número entero negativo |
| 0 | cero |
| 19.43 | número de coma flotante
| -45.245 | número de coma flotante negativo |
| 0.4567 | número de coma flotante fraccionario |
| 8.23e+21 | número de coma flotante en notación exponencial |

### Declarar una variable numérica

Puedes [asignar](/blocks/variables/assign) un número a una variable:

#### #declareexample

```block
let num = 42
```

### Operadores aritméticos

Los siguientes operadores aritméticos trabajan con números y devuelven un [número](/types/number):

* Suma: `1 + 3`
* Resta: `1 - 3 `
* Multiplicación: `3 * 2`
* División entera: `7 / 3`
* El módulo está disponible en la [biblioteca de matemáticas](/blocks/math)

### Operadores de comparación

Los siguientes operadores de comparación trabajan con números y devuelven un [booleano](/blocks/logic/boolean):

* igual: `(3 + 1) = 4`
* distinto: `3 != 4`
* menor o igual: `3 <= 4`
* menor que: `3 < 4`
* mayor o igual: `4 >= 3`
* mayor que: `4 > 3`

## #print

### Funciones que devuelven un número

Algunas funciones devuelven un número que puedes guardar en una variable. 

### #functionreturnexample

```block
let abs = Math.abs(-42)
```

### Funciones matemáticas

La [biblioteca de matemáticas](/blocks/math) contiene funciones matemáticas. Por ejemplo, la función `min` devuelve el menor de los dos parámetros de entrada `x` e `y`:

```block
let lowest = Math.min(-42, 1000)
```

### Véase también

[Matemática](/blocks/math), [var](/blocks/variables/var), [booleano](/blocks/logic/boolean)
