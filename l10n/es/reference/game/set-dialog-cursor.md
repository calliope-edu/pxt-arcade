# fijar cursor del cuadro de diálogo

Establece la imagen del cursor del cuadro de diálogo.

```sig
game.setDialogCursor(null)
```

El cursor del cuadro de diálogo es una imagen pequeña que se muestra en el marco del diálogo. Le indica al jugador con qué botón se cierra el diálogo. Puedes cambiar el aspecto del cursor usando otra imagen.

Con una imagen vacía puedes volver a usar el cursor original (predeterminado):

```block
game.setDialogCursor(img``)
```

## Parámetros

* **cursor**: una [imagen](/types/image) que se usa como cursor del cuadro de diálogo.

## Ejemplos #example

Crea una nueva imagen de cursor redonda con una letra en negrita dentro. Establece la imagen como nuevo cursor del cuadro de diálogo.

```blocks
game.setDialogCursor(img`
. . 8 8 8 8 8 8 . . 
. 8 8 8 1 1 8 8 8 . 
8 8 8 1 8 8 1 8 8 8 
8 8 8 1 1 1 1 8 8 8 
8 8 8 1 8 8 1 8 8 8 
8 8 8 1 8 8 1 8 8 8 
. 8 8 8 8 8 8 8 8 . 
. . 8 8 8 8 8 8 . . 
`)
game.showLongText("A new, much bolder cursor!", DialogLayout.Center)
```

## Véase también #seealso

[fijar marco del cuadro de diálogo](/reference/game/set-dialog-frame),
[fijar color del texto de diálogo](/reference/game/set-dialog-text-color),
[mostrar texto largo](/reference/game/show-long-text)

