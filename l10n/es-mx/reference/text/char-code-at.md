# char Code At (código de carácter en)

Obtén el código de un carácter (letra, cifra o símbolo) de una posición de una cadena de texto.

```sig
"".charCodeAt(0)
```

Igual que la posición de una letra en el abecedario o el orden habitual de los caracteres en un idioma, los caracteres de la computadora tienen un código dentro de un juego de caracteres. Si un juego de caracteres solo tuviera los 5 caracteres "ABCDE", entonces 'A', como primer carácter, tendría el código `0` y 'D' tendría el código `3`.

Puedes descubrir el código de un carácter de una cadena de texto eligiéndolo por su posición en la cadena.

## Parámetros

- **index**: el [número](/types/number) de la posición en la cadena de texto cuyo código de carácter quieres obtener.

## Devuelve

- un [número](/types/string) que es el código, dentro del juego de caracteres, de la posición elegida en la cadena de texto.

## Ejemplo

Busca el código del carácter que está en la posición `6` de una cadena.

```blocks
let sentence = "Super space ship"
let myCharCode = sentence.charCodeAt(6)
```

## Véase también

[carácter en](/reference/text/char-at),
[substr](/reference/text/substr)