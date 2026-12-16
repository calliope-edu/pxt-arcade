# push

Añade un elemento al final de un arreglo.

```sig
["].push("Hola")
```

Quizá tienes un arreglo con 3 números, como 1, 2 y 3. Si quieres añadir otro número al final, puedes *empujarlo* (push) al arreglo. Se hace así:

```block
let thoseNumbers = [1, 2, 3];
thoseNumbers.push(4);
```

## Parámetros

* **item**: el elemento que se añade al final del arreglo.

## Ejemplo

Añade otro animal al final de tu lista de animales favoritos.

```blocks
let animales= ["Gato", "Perro", "Loro", "Pez dorado"];
animales.push("Cobaya");
```

## Véase también

[pop](/reference/arrays/pop), [unshift](/reference/arrays/unshift)