# mostrar texto largo

Muestra un cuadro de diálogo con un texto largo.

```sig
game.showLongText("", DialogLayout.Bottom)
```

Si quieres darle a tu jugador un mensaje largo, puedes usar un diálogo de texto largo. El diálogo aparece en el lugar de la pantalla que elijas: en uno de los bordes, en el centro o en toda la pantalla.

Cuando el jugador termina de leer el mensaje, el diálogo se cierra con el botón **A** y el juego continúa. Si el texto es demasiado largo para verlo de una vez, el jugador puede hacer clic en el cuadro de diálogo para pasar página.

## Parámetros

* **str**: un [texto](/types/string) que se muestra en el diálogo.
* **layout**: la posición del diálogo en la pantalla. Las posiciones son:
>* ``left``: el diálogo se muestra en el borde izquierdo de la pantalla
>* ``right``: el diálogo se muestra en el borde derecho de la pantalla
>* ``top``: el diálogo se muestra en el borde superior de la pantalla
>* ``bottom``: el diálogo se muestra en el borde inferior de la pantalla
>* ``center``: el diálogo se muestra en el centro de la pantalla
>* ``full screen``: el diálogo ocupa toda la pantalla

## Ejemplo #example

### Texto en todos los lados #ex1

Para cada botón del control que se pulse, muestra un diálogo de texto largo en una posición distinta de la pantalla.

```blocks
controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Long text on the left", DialogLayout.Left)
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Long text on the right", DialogLayout.Right)
})
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Long text on the top", DialogLayout.Top)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Long text on the bottom", DialogLayout.Bottom)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Long text in the center", DialogLayout.Center)
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Long text in full screen", DialogLayout.Full)
})
```

### Pasar las páginas del texto

Muestra un texto muy largo en un diálogo de texto largo cuando se pulse el botón **A**. Pasa las páginas del diálogo para ver todo el texto.

```blocks
let veryLongText = "A very"
for (let i = 0; i < 40; i++) {
    veryLongText = veryLongText + ", very"
}
veryLongText = veryLongText + " long text string!"
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText(veryLongText, DialogLayout.Center)
})
```

[fijar color del texto de diálogo](/reference/game/set-dialog-text-color)
