# Matemática

Uso de [números](/types/number), operaciones con números y funciones matemáticas.

## Valores numéricos: 0, 1, 2, 6.7, 10.083...

Simplemente números. A veces se llaman *literales numéricos*.

### Enteros: números enteros

```block
let num = 0;
num = 0;
num = 1;
num = 2;
```

### Decimales: números con parte fraccionaria #floatingpoints

Los números también pueden tener una parte fraccionaria. El punto decimal está entre las cifras del número. Los números de *coma flotante* pueden tener el punto decimal en cualquier lugar entre las cifras, como 3.14159 o 651.75.

```block
let num = 0
num = 6.7
num = 10.083
```

### Operaciones aritméticas binarias (+, -, \*, /)

Las operaciones básicas: sumar, restar, multiplicar y dividir.

```block
let mas = 0+1;
let weniger= 0-1;
let verdoppeln= 1*2;
let teilen= 8/4;
```

### Resto (%)

Es un operador extra para la división. Con él averiguas cuánto sobra cuando un número no se puede dividir exactamente entre otro.

Sabemos que 4/2 = 2, así que 4 se puede dividir entre 2. Pero 5/2 = 2 con resto 1. Por eso el módulo, 5 % 2 = 1, indica el resto que queda después de la división.

```block
let rest = 7%4;
```

### Exponente (**)

El operador de exponente multiplica el número de la izquierda por sí mismo tantas veces como indica el número de la derecha. Es decir, 4 ** 2 = 4 \* 4 y 2 ** 3 = 2 \* 2 \* 2. El área de un cuadrado con lados de longitud `5` es un lado multiplicado por otro. En un cuadrado todos los lados son iguales, así que:

```block
let side = 5;
let area = side * side;
```

Pero con el operador de exponente es lo mismo que:

```block
let side = 5;
let area = side ** 2;
```

El volumen de un cubo es tres lados multiplicados entre sí. Los dos volúmenes son iguales:

```block
let lado = 5;
let volumen1 = lado * lado * lado;
let volumen2 = lado ** 3;
```

## Multiplicar y dividir enteros

La multiplicación y la división enteras tratan los dos números con los que operan como números enteros. Si un número tiene parte fraccionaria, se corta antes de usarlo con el otro número. El resultado también es siempre un número entero.

### imul

La multiplicación entera de los números `3.9` y `4.2` da un valor de `12`, porque solo se multiplican los valores `3` y `4` de los números.

```block
let myInt = Math.imul(3.9, 4.2)
let myNumber = 3.9 * 4.2
```

### idiv

La división entera de los números `7.8` y `2.6` da un valor de `3`, porque solo se usan los valores `7` y `2` de los números.

```block
let myInt = Math.idiv(7.8, 2.6)
let myNumber = 7.8 / 2.6
```

## Raíz cuadrada

La raíz cuadrada de un número es otro número que, multiplicado por sí mismo, da el número original. Sabes que `2 * 2` = `4`, así que la raíz cuadrada de `4` es el número `2`. Se llama *raíz cuadrada* porque el área de un *cuadrado* se calcula multiplicando la longitud de dos lados iguales. La *raíz* es la longitud de un lado.

```block
let lado = 5
let cuadrado = lado * lado
let raiz = Math.sqrt(lado)
```

## Valor absoluto

El valor absoluto es el valor de un número sin su *signo* (+ o -). El valor absoluto de -5 es 5 y el valor absoluto de 5 también es 5.

```block
let item = Math.abs(-5);
```

## Mínimo/máximo de dos valores

Puedes obtener el menor o el mayor de dos números con las funciones [min](/reference/math/min) y [max](/reference/math/max).

* El mínimo de 2 y 9: **Math.min(2, 9)** es 2.
* El máximo de 3 y 9: **Math.max(3, 9)** es 9.

```block
let minval = Math.min(0, 1);
let maxval = Math.max(8, 2);
```

## Redondear

Si un número tiene parte fraccionaria, puedes cambiarlo al número entero más cercano. Eso se llama *redondear*. Si redondeas el número `6.78`, será `7`, y si redondeas `9.3` obtienes `9`. Si la parte fraccionaria de un número es mayor o igual que `0.5`, el número se redondea hacia arriba al siguiente entero. Si no, se redondea hacia abajo al entero anterior.

Los números negativos se redondean según su valor absoluto (el valor absoluto de `-8` es `8`). Así, `-5.23` pasa a ser `-5` y `-2.68` pasa a ser `-3`.

```block
let redondeado = Math.round(5.5)
```

## Redondear hacia arriba

Para cambiar un número al siguiente entero más alto, usas el valor *redondeado hacia arriba* (ceil). El valor redondeado hacia arriba de `1.234` es `2`, porque es el siguiente número entero más alto. Para el número negativo `-3.63`, el valor redondeado hacia arriba es `-3`, porque es el siguiente número entero más alto.

```block
siguienteMayor = Math.ceil(8.435)
```

## Redondear hacia abajo

Para cambiar un número al siguiente entero más bajo, usas el valor *redondeado hacia abajo* (floor). El valor redondeado hacia abajo de `8.76` es `8`, porque es el siguiente número entero más bajo. Para el número negativo `-6.17`, el valor redondeado hacia abajo es `-7`, porque es el siguiente número entero más bajo.

```block
let siguienteMenor = Math.floor(4.97)
```

## Truncar

Al *truncar* se quita la parte fraccionaria de un número. Si un número vale `54.234`, su valor truncado es `54`. Con un número negativo, truncar funciona igual. El valor truncado de `-34.913` es `-34`.

```block
let keinBruchteil = Math.trunc(87.23455)
```

## Valor aleatorio

Crea un número cualquiera entre un valor mínimo y un valor máximo. Si quieres un número aleatorio hasta 100, usas: **Math.randomRange(0, 100)**.

```block
let myRandom = Math.randomRange(0, 5);
```

## Véase también #seealso

[abs](/reference/math/abs), [min](/reference/math/min), [max](/reference/math/max), [randomRange](/reference/math/random-range)
