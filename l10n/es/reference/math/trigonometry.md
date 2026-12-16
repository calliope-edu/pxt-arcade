# Trigonometría

Funciones para calcular ángulos, longitudes de los lados de triángulos y posiciones en un círculo. Estas funciones también se usan para crear información para señales de onda.

## ¿Cómo es tu ángulo? Grados o radianes

Una brújula muestra dónde está el norte, y la dirección hacia allí es 0 grados (que es lo mismo que 360 grados). Si vas directamente hacia el este, tu dirección en la brújula marca 90 grados. Esa es también la medida del ángulo entre tu dirección y la dirección del norte. Si miras al norte y giras en el sitio hacia la derecha (en el sentido de las agujas del reloj), ves cómo la brújula pasa de 0 grados a 359 grados y vuelve a 0 grados. Una vuelta completa son, por tanto, 360 grados, un círculo completo.

Otra forma de medir ángulos usa números especiales para el tamaño de los círculos. Un círculo tiene dos números importantes. Se llaman *radio* y *pi*. El radio es la distancia desde el centro del círculo hasta su borde exterior. Hace mucho tiempo, la gente descubrió que, sea cual sea el tamaño de un círculo, siempre se obtiene el mismo número si se divide la longitud de su borde exterior entre la longitud de su radio. A ese número lo llamaron ***pi***. En realidad es **2** veces ***pi***, porque usaron la distancia completa a través del círculo, que son dos radios.

Ahora ya no tenemos que preocuparnos por el radio: basta con usar una parte de **2_pi_** para indicar dónde está un punto en el borde de un círculo. Una parte o el total de **2_pi_** se llama *radián*. También podemos usar radianes para medir un ángulo de dirección, igual que con la brújula. Solo que ahora damos la vuelta al círculo en **2_pi_** radianes en lugar de 360 grados.

### ~hint

#### ¿Qué número es *pi*?

Resulta que ***pi*** es un número *irracional*. Eso significa que tiene una parte decimal con más cifras de las que podemos mostrar. Por eso lo mejor es usar una constante en el código para el valor de ***pi***. Si tienes curiosidad, las primeras 32 cifras de ***pi*** son **3.1415926535897932384626433832795**.

Por suerte, puedes usar la constante integrada **Math.PI**.

### ~

En el código usas *radianes* para medir ángulos. Todas las funciones matemáticas de trigonometría usan radianes.

### ~hint

#### Pasar de grados a radianes

¿Cuántos radianes son 60 grados? Pues un grado son *(2 \* Math.PI / 360)* radianes. O, para hacerlo más sencillo, *(Math.PI / 180)* radianes. Así, 60 grados son *(60 \* Math.PI / 180)* radianes.

### ~

## Seno

Calcula la longitud del lado vertical (hacia arriba o hacia abajo) de un triángulo rectángulo con un ángulo determinado. Eso sí, el valor del *seno* es la longitud del lado vertical dividida entre la longitud del lado más largo, su *hipotenusa*.

¿Cuál es el seno de 30 grados? **Math.sin(30 \* Math.PI / 180)** es 0.5. El lado vertical de un triángulo rectángulo mide la mitad que el lado más largo cuando el ángulo opuesto es de 30 grados.

```typescript-ignore
let ySide = Math.sin(60 * Math.PI / 180)
```

## Coseno

Calcula la longitud del lado horizontal (hacia la izquierda o la derecha) de un triángulo rectángulo con un ángulo determinado. Eso sí, el valor del *coseno* es la longitud del lado horizontal dividida entre la longitud del lado más largo, su *hipotenusa*.

¿Cuál es el coseno de 45 grados? **Math.cos(45 \* Math.PI / 180)** es 0.707. La longitud del lado horizontal de un triángulo rectángulo es más o menos el 70 por ciento de la longitud del lado más largo cuando el ángulo entre ellos es de 45 grados.

```typescript-ignore
let xSide = Math.cos(45 * Math.PI / 180)
```

## Tangente

La tangente de un ángulo es su seno **dividido** entre su coseno. Así calculas la tangente de un ángulo de 30 grados:

```typescript-ignore
let tangent = Math.tan(30 * Math.PI / 180)
```

Es el mismo valor que:

```typescript-ignore
let tangent = Math.sin(30 * Math.PI / 180) / Math.sin(30 * Math.PI / 180)
```

## Funciones arco

Las funciones arco funcionan al revés que las otras funciones trigonométricas. En lugar de devolver la longitud de un lado a partir de un ángulo, las funciones arco te dan un ángulo a partir de la longitud de un lado de un triángulo rectángulo.

### ~ hint

#### Valores en el círculo unidad

Las funciones arco trabajan con longitudes del lado vertical y del lado horizontal de un triángulo rectángulo que son menores o iguales que `1`. El valor `1` representa el radio de un círculo que siempre mide `1` y que se llama *círculo unidad*. Eso significa que el lado vertical y el horizontal de un triángulo rectángulo cuyo radio (hipotenusa) es `1` siempre tienen valores entre `0` y `1`. Estos valores son los que necesitan las funciones **Math.asin()** y **Math.acos()**.

### ~

### asin

Para obtener un ángulo del triángulo rectángulo a partir de la longitud del lado vertical, usa la función **Math.asin()**. Para una longitud del lado vertical de `0.5`, devuelve un valor de `30` grados.

```typescript-ignore
let arcSine = Math.asin(0.5)* 180 / Math.PI
```

### acos

Para obtener un ángulo del triángulo rectángulo a partir de la longitud del lado horizontal, usa la función **Math.acos()**. Para una longitud del lado horizontal de `0.5`, devuelve un valor de `60` grados.

```typescript-ignore
let arcCosine = Math.acos(0.5)* 180 / Math.PI
```

### atan

El arcotangente devuelve un ángulo a partir del valor del lado vertical dividido entre el valor del lado horizontal. Sabemos que un triángulo con el lado vertical y el horizontal iguales tiene un ángulo de 45 grados. Así que, si damos el mismo valor a los lados `x` e `y` del triángulo, **Math.atan()** debería devolver un valor en radianes que equivale a 45 grados.

```typescript-ignore
let x = 1
let y = 1
let arcTangent = Math.atan(y / x) * 180 / Math.PI
```

### atan2

Math.atan2() se parece mucho a Math.atan(), solo que los valores del lado vertical y del horizontal se dan por separado, en lugar de ya divididos. Con lados iguales, obtienes el valor en radianes que equivale a 45 grados si usas los mismos valores para `x` e `y`.

```typescript-ignore
let x = 1
let y = 1
let arcTangent2 = Math.atan2(y, x) * 180 / Math.PI
```
