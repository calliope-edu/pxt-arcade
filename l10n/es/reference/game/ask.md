# preguntar

Hace una pregunta de sí o no que se responde con el botón **A** o **B**.

```sig
game.ask("")
```

Haces una pregunta que se responde pulsando el botón **A** o **B**. Si se pulsa **A**, el resultado es `true`. Si se pulsa **B**, el resultado es `false`. Si quieres, puedes añadir un subtítulo como segunda parte de tu pregunta.

## Parámetros

* **title**: un [texto](/types/string) con tu pregunta.
* **subtitle**: un [texto](/types/string) como segunda parte opcional de tu pregunta.

## Devuelve

* un valor [booleano](/types/boolean): `true` si se pulsó **A** como respuesta y `false` si se pulsó **B**.

## Ejemplo #example

Pregunta si se quiere jugar el siguiente nivel. Si es así, pon la puntuación a `0`. Si no, termina el juego.

```blocks
if (game.ask("Ready to play?", "Next: advanced level")) {
    info.setScore(0)
} else {
    game.gameOver(false)
}
```

## Véase también #seealso

[pedir texto](/reference/game/ask-for-string),
[pedir número](/reference/game/ask-for-number)