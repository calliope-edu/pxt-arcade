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

Los números también pueden tener una parte fraccionaria. El punto decimal está entre las cifras del número. Pero los números de *coma flotante* pueden tener el punto decimal en cualquier lugar entre las cifras, como: 3.14159 o 651.75.

```block
let num = 0
num = 6.7
num = 10.083
```

## Operaciones aritméticas binarias (+, -, \*, /)

Las operaciones básicas: sumar, restar, multiplicar y dividir.

```block
let mas = 0+1;
let weniger= 0-1;
let verdoppeln= 1*2;
let teilen= 8/4;
```

### Resto (%)

Es un operador extra para la división. Con él averiguas cuánto sobra cuando un número no se puede dividir exactamente entre otro.

Sabemos que 4 / 2 = 2, así que 4 se puede dividir entre 2. Pero 5 / 2 = 2 con resto 1. Por eso el módulo, 5 % 2 = 1, indica cuánto sobra después de la división.

```block
let rest = 7%4;
```

### Exponente (**)

El signo de exponente multiplica el número de la izquierda por sí mismo tantas veces como indica el número de la derecha. Es decir, 4 ** 2 = 4 \* 4 y 2 ** 3 = 2 \* 2 \* 2. El área de un cuadrado con lados de longitud `5` es un lado multiplicado por otro. En un cuadrado todos los lados son iguales, así que:

```block
let side = 5;
let area = side * side;
```

Pero con el signo de exponente es lo mismo que:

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

## Raíz cuadrada

La raíz cuadrada de un número es otro número que, multiplicado por sí mismo, da el número original. Sabes que `2 * 2` = `4`, así que la raíz cuadrada de `4` es `2`. Se llama *raíz cuadrada* porque el área de un *cuadrado* se calcula multiplicando la longitud de dos lados iguales. La *raíz* es la longitud de un lado.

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

Con las funciones min () y max () puedes obtener el menor o el mayor de dos números.

* El mínimo de 2 y 9: **Math.min(2, 9)** es 2.
* El máximo de 3 y 9: **Math.max(3, 9)** es 9.

```block
let minval = Math.min(0, 1);
let maxval = Math.max(8, 2);
```

## Redondear

Si un número tiene parte fraccionaria, puedes cambiarlo al número entero más cercano. Esto se llama *redondear*. Si redondeas `6,78` obtienes `7`, y si redondeas `9,3` obtienes `9`. Si la parte fraccionaria es mayor o igual que `0,5`, el número se redondea hacia arriba al siguiente entero. Si no, se redondea hacia abajo al entero anterior.

Los números negativos se redondean según su valor absoluto (el valor absoluto de `-8` es `8`). Así, `-5,23` pasa a `-5` y `-2,68` a `-3`.

```block
let redondeado = Math.round(5.5)
```

## Redondear hacia arriba

Para cambiar un número al siguiente entero mayor, usas el valor *redondeado hacia arriba* (ceil). El valor redondeado hacia arriba de `1,234` es `2`, porque es el siguiente número entero mayor. Para el número negativo `-3.63`, su valor redondeado hacia arriba es `-3`, porque es el siguiente entero mayor.

```block
siguienteMayor = Math.ceil(8.435)
```

## Redondear hacia abajo

Para cambiar un número al siguiente entero menor, usas el valor *redondeado hacia abajo* (floor). El valor redondeado hacia abajo de `8,76` es `8`, porque es el siguiente número entero menor. Para el número negativo `-6.17`, el valor redondeado hacia abajo es `-7`, porque es el siguiente entero menor.

```block
let siguienteMenor = Math.floor(4.97)
```

## Truncar

Al *truncar* se quita la parte fraccionaria de un número. Si un número vale `54.234`, su valor truncado es `54`. Con un número negativo funciona igual: el valor truncado de `-34.913` es `-34`.

```block
let keinBruchteil = Math.trunc(87.23455)
```

## Valor aleatorio

Crea un número cualquiera entre un valor mínimo y un valor máximo. Si quieres un número aleatorio hasta 100, usas: **Math.randomRange(0, 100)**.

```block
let myRandom = Math.randomRange(0, 5);
```

## Trigonometría

Funciones para calcular ángulos, lados de triángulos y posiciones en un círculo. Estas funciones también se usan para crear información sobre ondas de señal.

### ¿Cuál es tu ángulo? Grados o radianes

Una brújula muestra dónde está el norte, y eso son 0 grados (que también son 360 grados). Si caminas directamente hacia el este, tu dirección será 90 grados en la brújula. Esto también es la medida del ángulo entre tu camino y el camino hacia el norte. Si miras al norte y giras hacia la derecha (en el sentido de las agujas del reloj), verás que la brújula cambia de 0 grados hasta 359 grados y vuelve a 0 grados. Una vuelta completa son 360 grados, es decir, un círculo entero.

Otra forma de medir ángulos es usar números relacionados con el tamaño de un círculo. Un círculo tiene dos números importantes: el *radio* y *pi*. El radio es la distancia desde el centro del círculo hasta el borde. Hace mucho tiempo, la gente descubrió que, sea el círculo grande o pequeño, si divides la longitud del borde entre la longitud de su radio, siempre obtienes el mismo número. Decidieron llamar a ese número ***pi***. En realidad es **2** veces ***pi***, porque usaron toda la longitud a través del círculo, que son dos radios.

Ahora ya no tenemos que preocuparnos por el radio: podemos usar una parte de **2_pi_** para saber dónde está cualquier punto del borde de un círculo. Las partes de **2_pi_** se llaman *radianes*. También podemos usar radianes para medir el ángulo de una dirección, igual que con la brújula. Solo que ahora damos la vuelta al círculo con **2_pi_** radianes en lugar de 360 grados.

### ~hint

**¿Qué número es *pi*?**

Resulta que ***pi*** es un número *irracional*. Eso significa que tiene una parte fraccionaria con más cifras de las que podemos mostrar. Por eso lo mejor es usar en el código una constante para el valor de ***pi***. Por si tienes curiosidad, las primeras 32 cifras de ***pi*** son **3.1415926535897932384626433832795**.

Por suerte, puedes usar la constante integrada **Math.PI**.

### ~

En el código usas *radianes* para medir ángulos. Todas las funciones matemáticas de trigonometría usan radianes.

### ~hint

**Pasar de grados a radianes**

¿Cuántos radianes son 60 grados? Bueno, un grado son *(2 \* Math.PI / 360)* radianes. O, para hacerlo más fácil, *(Math.PI / 180)* radianes. Así que 60 grados son *(60 \* Math.PI / 180)* radianes.

### ~

### Seno

Calcula la longitud del lado vertical (hacia arriba o hacia abajo) de un triángulo rectángulo para un ángulo dado. Pero el valor del *seno* es la longitud del lado vertical dividida entre la longitud del lado más largo, su *hipotenusa*.

¿Cuál es el seno de 60 grados? **Math.sin(60 \* Math.PI / 180)** da 0.5. El lado vertical de un triángulo rectángulo mide la mitad del lado más largo cuando el ángulo opuesto es de 60 grados.

```typescript-ignore
let ySide = Math.sin(60 * Math.PI / 180)
```

### Coseno

Calcula la longitud del lado horizontal de un triángulo rectángulo para un ángulo dado. Pero el valor del *coseno* es la longitud del lado horizontal dividida entre la longitud del lado más largo, su *hipotenusa*.

¿Cuál es el coseno de 45 grados? **Math.cos(45 \* Math.PI / 180)** da 0,707. La longitud del lado horizontal de un triángulo rectángulo es aproximadamente el 70 por ciento de la longitud del lado más largo cuando el ángulo entre ellos es de 45 grados.

```typescript-ignore
let xSide = Math.cos(45 * Math.PI / 180)
```

## Véase también

[Rango aleatorio](/reference/math/random-range)
