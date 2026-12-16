# reverse

Invierte el orden de todos los elementos del arreglo.

```sig
["Hola", "Adiós"].reverse();
```

Todos los elementos del arreglo cambian de posición. Los elementos, que van de la posición más baja a la más alta, reciben un orden nuevo. El elemento de la posición más alta pasa a la posición más baja, y así sucesivamente. El arreglo `9, 8, 3, 5, 9, 8, 7, 2` queda como `2, 7, 8, 9, 5, 3, 8, 9` después de invertirlo.

Quizá te des cuenta de que, en un arreglo con un número impar de elementos, el elemento del medio se queda en su sitio.

# Devuelve

* El mismo arreglo, pero en orden inverso.

# Ejemplo

Invierte los colores del arcoíris. A un arcoíris al revés podrías llamarlo "síoircra".

```blocks
let rainbow = ["rojo", "naranja", "amarillo", "verde", "azul", "indigo", "violeta"];
rainbow.reverse();
```