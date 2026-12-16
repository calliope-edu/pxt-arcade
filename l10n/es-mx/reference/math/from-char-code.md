# from Char Code

Crea una cadena de un solo carácter a partir de un número de código de carácter.

```sig
String.fromCharCode(0);
```

Para que las computadoras puedan usar texto, cada letra y cada símbolo necesita un número que lo distinga de todos los demás. Además, cada idioma tiene sus propias letras y símbolos. El grupo completo de letras y símbolos que usa una computadora para un idioma se llama *juego de caracteres*.

Imagina que has inventado tu propio idioma que solo usa estas letras: `A, B, C, D, E, F`. Tu idioma tiene un juego de caracteres de 6 letras. Si la letra `A` es la primera de tu juego de caracteres, tiene el código de carácter `0`. Entonces el código de carácter de `F` es `5`.

Uno de los primeros y más populares juegos de caracteres usados en computadoraes es [ASCII](https://wikipedia.org/wiki/ASCII). En ASCII hay muchos caracteres, así que la letra `A` tiene el código `65`.

La mayoría de los juegos de caracteres más nuevos conservaron todas las letras y símbolos de ASCII y añadieron muchos más. Por eso es normal que los códigos de las letras antiguas de ASCII funcionen en los juegos nuevos. Cada vez que usas una computadora, escribes letras y símbolos de un juego de caracteres y se muestran letras y símbolos de un juego de caracteres.

Así puedes obtener la letra `B`:

```block
let letItBe = String.fromCharCode(66);
```

## Parámetros

* **code**: el [número](/types/number) de código de la letra, la cifra u otro símbolo (como los signos de puntaje) en el juego de caracteres.

## Devuelve

* una [cadena](/types/string) de un solo carácter, que es una letra o un símbolo elegido del juego de caracteres.

## Ejemplo

¡Descifra un mensaje secreto a partir de una serie de números!

```blocks
let secret = [67, 111, 111, 107, 105, 101, 115, 33];
let decoded = "";
for (let code of secret) {
    decoded = decoded + String.fromCharCode(code);
}
```

## Véase también

[parse Float](/reference/text/parse-float)
