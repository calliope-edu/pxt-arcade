# get

Obtiene un valor de un arreglo en un índice determinado.

```block
let item = [""][0]
```

## Parámetros

* **index**: un [número](/types/number) que es la posición del arreglo de la que se quiere obtener un valor.

## Devuelve

* un valor del arreglo que está en el índice elegido. El valor tiene el [tipo](/types) que coincide con los demás elementos del arreglo.

### ~hint

**¡Fuera de los límites! (Out-of-Bounds)**

Si intentas obtener un valor de un lugar (índice) que está más allá de la longitud actual del arreglo, el valor devuelto es el [número](/types/number) `0`.

### ~

## Ejemplo

```blocks
let directions = ["Norte", "Sur", "Este", "Oeste"];
let path = "Gira hacia el " + directions[3];
```

## Véase también

[index of](/reference/arrays/index-of)