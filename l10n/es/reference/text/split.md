# dividir

Divide una cadena en cadenas más pequeñas usando una cadena separadora que indica dónde cortar la cadena grande.

```sig
"".split(",")
```

Una cadena se divide en una o más cadenas más cortas buscando una cadena especial dentro de la cadena grande y cortándola justo en esa cadena. Esa cadena especial se llama _separador_. La cadena separadora muchas veces es un solo carácter, pero también puede ser más larga si quieres. Las cadenas más pequeñas que salen al dividir se devuelven en un [arreglo](/types/array) de cadenas.

Si una cadena tiene una lista de animales y cada nombre de animal tiene una coma al final, esa coma puede ser el separador.

```block
let animals = "giraffe,lion,wolf,hippo,cat,racoon"
```

Si la cadena de animales se divide con la coma, se crea un arreglo de nombres de animales.

```block
let animals = "giraffe,lion,wolf,hippo,cat,racoon"
let animalNames = animals.split(",")
```

Si quieres obtener la cadena `"hippo"`, simplemente elige la cadena de `animalNames` en el índice `3`.

```block
let animals = "giraffe,lion,wolf,hippo,cat,racoon"
let animalNames = animals.split(",")
let hippo = animalNames[3]
```

Además de usar un separador, la operación de dividir puede usar un parámetro **limit**. Este limita el número de cadenas más pequeñas que se separan de la cadena grande. En los ejemplos hay `6` nombres de animales en la cadena `animals`. Si solo quisieras los `2` primeros animales de esa cadena, puedes poner el límite en `2`.

```typescript
let animals = "giraffe,lion,wolf,hippo,cat,racoon"
let animalNames = animals.split(",",2)
```

Ahora el arreglo `animalNames` que resulta solo tendrá `"giraffe"` y `"lion"` como elementos.

## Parámetros

* **separador**: una [cadena](/types/string) que indica a la operación de dividir dónde debe cortarse la cadena grande en cadenas más pequeñas.
* **limit**: un [número](/types/number) que indica el número máximo de cadenas más pequeñas que se pueden separar de la cadena grande. El límite puede ser mayor que el número de cadenas que se pueden separar, pero solo se devuelven las cadenas que sea posible separar.

## Devuelve

* un [arreglo](/types/array) de cadenas que contiene las cadenas más pequeñas separadas en el separador.

## Ejemplos #examples

### Obtén los colores del arcoíris #ex1

Divide una cadena con los nombres de los colores del arcoíris en una lista de colores.

```blocks
let rainbow = "red, orange, yellow, green, blue, indigo, violet"
let colors = rainbow.split(",")
```

### Mensaje secreto #ex2

Descifra un mensaje secreto de una frase que está "liada" con caracteres de más. Los caracteres de más se llaman `messageKey`. La cadena se divide con la messageKey (clave del mensaje).

```blocks
let message = ""
let messageKey = "j8it62we"
let secret = "j8it62weHelj8it62welo,j8it62we mj8it62wey namj8it62wee ij8it62wes Sanj8it62wedy"
let decoded = secret.split(messageKey)
for (let word of decoded) {
    message = "" + message + word
}
```

## Véase también #seealso

[substr](/reference/text/substr)