# ajustar intervalo

Convierte un valor de un rango de números en un valor de otro rango de números.

```sig
Math.map(0, 0, 0, 0, 0)
```

*Map* (ajustar intervalo) es pasar de un rango de números a otro. Si un perro puede vivir hasta 16 años y una persona vive hasta 87 años, ¿cómo haces que una vida de 16 años se parezca a una vida de 87 años? Dirás que un año de perro equivale a varios años humanos. Esto es una *correspondencia* entre años de perro y años humanos.

Fahrenheit y Celsius son formas distintas de medir la temperatura. Celsius no usa el mismo número de grados que Fahrenheit, así que en un grado Celsius hay más energía. Si quieres convertir una temperatura de Fahrenheit (algo entre congelar y hervir, por ejemplo) a Celsius, puedes usar `Math.map(50, 32, 212, 0, 100)`. Así, `50` grados Fahrenheit pasan a ser `10` grados Celsius.

## Parámetros

* **value**: un [número](/types/number) que quieres convertir de un rango a otro.
* **fromLow**: el [número](/types/number) más bajo del rango *desde* el que conviertes.
* **fromHigh**: el [número](/types/number) más alto del rango *desde* el que conviertes.
* **toLow**: el [número](/types/number) más bajo del rango *al* que conviertes.
* **toHigh**: el [número](/types/number) más alto del rango *al* que conviertes.

## Devuelve

* un valor nuevo, un [número](/types/number) que se ha convertido a partir del **value** original pasando del rango **from** al rango **to**.

# Ejemplo #example

Usa una correspondencia de edades para averiguar la edad en "años humanos" de un perro que tiene `7` años.

```block
let hundeAlter = 7 
let menschenAlter = Math.map(hundeAlter, 1, 16, 15, 87) 
```

## Véase también

[restringir](/reference/math/constrain)
