# pedir número

Pide un número al jugador o a la jugadora.

```sig
game.askForNumber("")
```

Se pide al jugador o a la jugadora que introduzca un número. Se muestra tu mensaje, y con el teclado numérico se elige el número que se devolverá. Cada cifra de la respuesta se elige con el botón **A**. Puedes limitar la cantidad de cifras que se pueden introducir.

Para terminar, se elige **OK** y se pulsa el botón **A**. La respuesta se devuelve entonces a tu programa.

## Parámetros

* **message**: un [texto](/types/string) con la pregunta que pide una respuesta.
* **answerLength**: la [cantidad](/types/number) de cifras que se pueden introducir. El máximo es `10` y el valor predeterminado es `6`.

## Devuelve

* un [número](/types/number), la respuesta introducida.

## Ejemplo #example

Pregunta cuántas veces se debe repetir el código.

```blocks
let numOfRepeats = game.askForNumber("How many times should this repeat?")
for (let i = 0; i < numOfRepeats; i++) {
    game.splash("repeated");
}
```

## Véase también #seealso

[preguntar](/reference/game/ask),
[pedir texto](/reference/game/ask-for-string)