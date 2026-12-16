# substr (subcadena)

Toma una parte de una cadena para obtener una cadena más pequeña (subcadena).

```sig
"".substr(0, 0)
```

Puedes copiar una parte de otra cadena tomando una *subcadena* de ella. Una subcadena nueva se crea copiando un número determinado de caracteres de la primera cadena, empezando en una posición inicial.

Puedes crear una cadena que solo contenga la palabra `"there"` de una cadena más grande, que es `"Hello there!!!"`. Para hacerlo, se copia una subcadena a partir de la posición `6` que contiene los `5` caracteres siguientes. Se hace así:

```block
let there = "Hello there!!!".substr(6, 5)
```

Si quieres copiar la subcadena hasta el final de la primera cadena, indica solo una posición inicial y no pongas el parámetro ***length***, o ponlo en `0`. Así se copia todo lo que hay en la primera cadena a partir de la posición `6`. En este caso, la subcadena contiene `"there!!!"`.

```block
let there = "Hello there!!!".substr(6)
// - or -
let there = "Hello there!!!".substr(6, 0)
```

## Parámetros

* **start**: un [número](/types/number) que es la posición a partir de la que se copia de la cadena original. 
* **length**: (opcional) un [número](/types/number) que es el número de caracteres que se copian de la cadena original. Si *length* no está o es `0`, se copia el resto de la cadena a partir de *start*. Si *length* es menor que `0`, se devuelve una cadena sin contenido (cadena vacía).

## Devuelve

* una nueva [cadena](/types/string) que es una parte de la cadena original.

## Ejemplo

Copia los sustantivos de esta frase en dos cadenas más pequeñas.

```blocks
let sentence = "The mountains have snow"
let mountains = sentence.substr(4, 9)
let snow = sentence.substr(19)
```

## Véase también

[carácter en](/reference/text/char-at)