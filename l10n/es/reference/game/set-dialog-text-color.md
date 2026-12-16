# fijar color del texto de diálogo

Establece el color del texto que se muestra en el diálogo de texto largo.

```sig
game.setDialogTextColor(0)
```

## Parámetros

* **color**: el [número](/types/number) del color con el que se muestra el texto del diálogo.

## Ejemplo #example

Muestra texto con el color `10` en el diálogo de texto largo.

```blocks
game.setDialogTextColor(10)
game.showLongText("Some long text with color!", DialogLayout.Center)
```

## Véase también #seealso

[fijar marco del cuadro de diálogo](/reference/game/set-dialog-frame),
[fijar cursor del cuadro de diálogo](/reference/game/set-dialog-cursor),
[mostrar texto largo](/reference/game/show-long-text)


