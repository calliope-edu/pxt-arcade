# convertir a texto

Convierte un valor de cualquier [tipo](/types) en una [cadena](/types/string) de texto.

```sig
convertToText(123)
```

## Parámetros

* **value**: un valor de cualquier [tipo](/types) que quieres convertir en una [cadena](/types/string).

## Devuelve

* una [cadena](/types/string) que representa **value** como texto.

## Ejemplo #example

Convierte un valor booleano y un número en cadenas y únelos en una frase.

```blocks
let myBoolean = false
let myNumber = 0

myBoolean = true
myNumber = 123

let myString = "It is " + convertToText(myBoolean) + " that " + convertToText(myNumber) + " is now a string!"
```

## Véase también #seealso

[parse int](/reference/text/parse-int), 
[parse float](/reference/text/parse-float)
