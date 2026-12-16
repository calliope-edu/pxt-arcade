# char At

Obtén un carácter (letra, número o símbolo) de una posición de una cadena de texto.

```sig
"".charAt(0);
```

Puedes descubrir qué carácter hay en cualquier posición de un texto. Podrías tener un texto que dice `"Hola, tú!"`. El carácter de la posición 6 es `'t'`. La palabra "Hola", la coma y el espacio ocupan las posiciones 0-5, así que 't' está en la posición 6. Para obtener el carácter de esa posición, la letra `'t'`, puedes usar un bloque como este:

```block
let begruessen = "Hola, tú!";
let tee = begruessen.charAt(6);
```

## Parámetros

* **Index**: el [número](/types/number) de la posición en la cadena de texto de la que quieres obtener un carácter.

## Devuelve

* una [cadena](/types/string) de un solo carácter, tomado de la posición elegida de la cadena de texto.

## Ejemplo

Crea una frase nueva y divertida a partir de una frase que ya existe, eligiendo una letra sí y otra no.

```blocks
let sentence = "Cinnamon vanilla latte";
let funnySentence = "";
for (let i = 0; i < sentence.length; i++) {
    if (i % 2 > 0) {
        funnySentence = funnySentence + sentence.charAt(i);
    }
}
```

## Véase también

[char code at](/reference/text/char-code-at), [substr](/reference/text/substr)