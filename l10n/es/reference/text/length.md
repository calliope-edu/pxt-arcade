# longitud

Número de caracteres de la cadena.

```block
let text = "";
text.length;
```

## Devuelve

* un [número](/types/number) que es la longitud (número de caracteres) de la cadena de texto.

## Ejemplo

Añade texto a una cadena hasta que tenga al menos 100 caracteres.

```blocks
let tooShort = "";
while (tooShort.length < 100)
{
    tooShort = tooShort + "add some more...";
}
```