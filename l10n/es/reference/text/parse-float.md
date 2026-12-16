# parse Float

Convierte un texto que solo contiene números en un valor de número decimal (coma flotante).

```sig
parseFloat("0.5");
```

Puedes convertir un texto con caracteres numéricos en un valor real de coma flotante. El texto solo puede estar formado por números. Además, también cuentan los caracteres `'-'` y `'.'`.

Si el texto contiene otros caracteres, como por ejemplo `"-5.g5u7"`, solo se devuelve `-2`, porque es el mejor intento de convertir el texto en un número. Intenta no mezclar números con letras u otros caracteres.

## ~ hint

**Potencias de 10**

Si el texto tiene la letra **'e'** detrás de los caracteres numéricos y luego más caracteres numéricos, como **"2e4"**, entonces los caracteres numéricos que van detrás de la **'e'** son un *exponente* de **10**. Esto significa que una cadena con `"7.5e2"` tiene el valor `750` cuando se convierte en un valor de coma flotante. Esto es porque el `2` detrás de la `e` son 2 potencias de diez, que es igual a `10 * 10` o `100`. El valor que resulta es entonces `7.5 * 100`, que es igual a `750`.

## ~

## Devuelve

* un [número](/types/string) de coma flotante para el número escrito en la cadena.

## Ejemplo #exsection

Toma las primeras cifras de PI de la frase y conviértelas en un número.

```blocks
let text = "pi is 3.14...";
let pi = parseFloat(text.substr(6, 3));
```

## Véase también #seealso

[parse int](/reference/text/parse-int)