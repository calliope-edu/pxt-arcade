# pedir texto

Pide un texto al jugador o a la jugadora.

```sig
game.askForString("")
```

Se pide al jugador o a la jugadora que introduzca un texto. Se muestra tu mensaje y, debajo, se eligen los caracteres de la respuesta. Cada carácter de la respuesta se elige con el botón **A**. Puedes limitar la cantidad de caracteres que se pueden introducir.

Para terminar, se elige **OK** y se pulsa el botón **A**. El texto de la respuesta se devuelve entonces a tu programa.

## Parámetros

* **message**: un [texto](/types/string) con la pregunta que pide una respuesta.
* **answerLength**: la [cantidad](/types/number) de caracteres que se pueden introducir. El máximo es `24` y el valor predeterminado es `12`.

## Devuelve

* un [texto](/types/string), la respuesta introducida.

## Ejemplo #example

Pide un código de desbloqueo para continuar el juego.

```blocks
let unlock = "98745"
if (game.askForString("unlock code:", 5) != unlock) {
    game.gameOver(false)
}
```

## Véase también #seealso

[preguntar](/reference/game/ask),
[pedir número](/reference/game/ask-for-number)