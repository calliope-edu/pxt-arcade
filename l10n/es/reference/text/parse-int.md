# parse Int

Convierte un texto formado solo por caracteres numéricos en un número entero.

```sig
parseInt("0");
```

Puedes convertir una cadena de texto con caracteres numéricos en un valor entero real. El texto solo puede estar formado por números. Además, también cuentan los caracteres `'-'` y `'.'`. Pero solo la parte *entera* (a la izquierda del punto decimal) se convierte en un número.

Si el texto contiene otros caracteres, como por ejemplo `"-2g5u7"`, solo se devuelve `-2`, porque es el mejor intento de convertir el texto en un número. Intenta no mezclar números con letras u otros caracteres.

## ~ hint

**Potencias de 10**

Si el texto tiene la letra **'e'** detrás de los caracteres numéricos y luego más caracteres numéricos, como **"2e4"**, entonces los caracteres numéricos que van detrás de la **'e'** son un *exponente* de **10**. Esto significa que una cadena con `"7.5e2"` tiene el valor `750` cuando se convierte en un valor de coma flotante. Esto es porque el `2` detrás de la `e` son 2 potencias de diez, que es igual a `10 * 10` o `100`. El valor que resulta es entonces `8 * 1000`, que es igual a `8000`.

## ~

## Devuelve

* un [número](/types/string) que representa el número del texto.

## Ejemplo #exsection

Toma la temperatura del texto sobre la temperatura y conviértela en un número.

```blocks
let gefrorenesWasser = "El agua se congela a 0 grados Celsius.";
let gefroren = parseInt(gefrorenesWasser.substr(20, 1));
```

## Véase también #seealso

[parse Float](/reference/text/parse-float)