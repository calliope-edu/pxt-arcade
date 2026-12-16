# mostrar título

Muestra un título y un subtítulo en la pantalla.

```sig
game.splash("")
```

Puedes mostrar un título en la pantalla al principio de tu juego o más adelante. Si quieres dar más información, puedes añadir un subtítulo. El texto del título desaparece cuando pulsas un botón.

## Parámetros

* **title**: un [texto](/types/string) con el texto de tu título.
* **subtitle**: un [texto](/types/string) como segunda línea opcional del título.

## Ejemplo #example

Muestra la pantalla de título del juego antes de que se muestre el menú.

```blocks
game.splash("Magical Forest", "Find your way out!!!")
let choice = game.askForString("Choose game: (1) Thick Woods, (2) Valley Grove", 1)
```

## Véase también #seealso

[preguntar](/reference/game/ask)