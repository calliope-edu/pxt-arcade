# fijar marco del cuadro de diálogo

Establece la imagen del marco del cuadro de diálogo de texto largo.

```sig
game.setDialogFrame(null)
```
Un marco de diálogo incluye el borde exterior y el interior del diálogo. Creas un marco de diálogo haciendo una [imagen](/types/image) cuyos píxeles representan el borde y el interior del marco.

La imagen del marco necesita suficientes píxeles para que el diálogo sepa cómo debe ser el diseño del marco. El marco más sencillo es una imagen de 3 filas y 3 columnas. Eso basta para indicar de qué colores son los bordes y de qué color es el centro:

```block
game.setDialogFrame(img`
9 9 9 
9 5 9 
9 9 9 
`)
```

Con una imagen vacía puedes volver a poner el marco original (predeterminado):

```block
game.setDialogFrame(img``)
```

## Parámetros

* **frame**: una [imagen](/types/image) que se usa como marco del cuadro de diálogo.

## Ejemplos #example

### Marco sencillo

Muestra un mensaje en un diálogo con un marco sencillo hecho con una imagen de `3` x `3`.

```blocks
game.setDialogFrame(img`
3 3 3
3 9 3
3 3 3
`)
game.showLongText("A really simple frame here", DialogLayout.Center)
```

### Marco elegante #ex2

Crea un nuevo marco de diálogo con un borde elegante y un color en el interior.

```blocks
game.showLongText("Here's the old frame...", DialogLayout.Center)
game.setDialogFrame(img`
2 2 1 1 2 2 1 1 2 2 1 1 
2 9 9 9 9 9 9 9 9 9 9 1 
1 9 9 9 9 9 9 9 9 9 9 2 
1 9 9 9 9 9 9 9 9 9 9 2 
2 9 9 9 9 9 9 9 9 9 9 1 
2 9 9 9 9 9 9 9 9 9 9 1 
1 9 9 9 9 9 9 9 9 9 9 2 
1 9 9 9 9 9 9 9 9 9 9 2 
2 9 9 9 9 9 9 9 9 9 9 1 
2 9 9 9 9 9 9 9 9 9 9 1 
1 9 9 9 9 9 9 9 9 9 9 2 
1 1 2 2 1 1 2 2 1 1 2 2 
`)
game.showLongText("How do you like my new fancy frame?", DialogLayout.Center)
```

## Véase también #seealso

[fijar cursor del cuadro de diálogo](/reference/game/set-dialog-cursor),
[fijar color del texto de diálogo](/reference/game/set-dialog-text-color),
[mostrar texto largo](/reference/game/show-long-text)

