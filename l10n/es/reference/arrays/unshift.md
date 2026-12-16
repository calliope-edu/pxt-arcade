# unshift

Añade un elemento al principio de un arreglo.

```sig
[""].unshift("Hola")
```

Quizá tienes un arreglo con 3 números, como 1, 2 y 3. Si quieres añadir otro número al principio, puedes meterlo en el arreglo con *unshift*. Se hace así:

```block
let thoseNumbers = [1, 2, 3];
let head = 0;
head = thoseNumbers.unshift(0);
```

## Parámetros

* **item**: el elemento que se añade al principio del arreglo.

## Ejemplo

Crea un arreglo que simule un tren. Coloca las partes del tren en el orden correcto.

```blocks
let count = 0
let part = ""
let train: string[] = []
let parts = ["flatcar", "boxcar", "tanker", "engine", "flatcar", "caboose", "boxcar"]
while (parts.length > 0) {
    part = parts.shift()
    if (parts.length > 1) {
        if (part == "engine") {
            parts.push(part)
        } else if (part == "caboose") {
            train.push(part)
        } else {
            count = train.unshift(part)
        }
    } else {
        count = train.unshift(part)
    }
}
```

## Véase también

[shift](/reference/arrays/shift), [push](/reference/arrays/push)