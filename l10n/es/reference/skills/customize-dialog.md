## Personalizar un diálogo

Con el bloque ``||game:mostrar texto largo||`` se muestra un texto en un _diálogo_ con marco en la pantalla. El texto, el marco del diálogo y el cursor se muestran con colores por defecto. Si quieres adaptar estos elementos a los colores de tu juego, puedes elegir tus propios colores e imágenes para ellos.

### Diálogos

Un diálogo es un recuadro con marco y un mensaje de texto que tapa una parte de la pantalla mientras se muestra. Un diálogo se crea con el bloque ``||game:mostrar texto largo||``. El texto, el marco del diálogo y el cursor tienen colores e imágenes por defecto.

```block
game.showLongText("This is a text dialog with default colors, frame, and cursor.", DialogLayout.Center)
```

#### Elementos del diálogo

* El mensaje que se muestra en el diálogo es lo que indicas como parámetro de texto en ``||game:mostrar texto largo||``.
* El marco del diálogo es una imagen que se muestra como fondo detrás del mensaje de texto.
* El cursor del diálogo es un símbolo que te indica que pulses un botón para cerrar el diálogo y seguir con tu juego.

```sim
game.showLongText("This is a text dialog with default colors, frame, and cursor.", DialogLayout.Center)
```

### Cambiar el color del texto

Un color propio para el texto de un mensaje de diálogo se fija con el bloque ``||game:fijar color del texto de diálogo a||``.

```blocks
game.setDialogTextColor(2)
game.showLongText("Let's use red for the dialog text color.", DialogLayout.Top)
```

### Cambiar el marco del diálogo

El marco del diálogo es una imagen de fondo que indica qué se muestra detrás del texto del mensaje del diálogo. Normalmente la imagen tiene un color de borde en su contorno y un color liso o un patrón en el resto del fondo. Si la imagen del marco es más pequeña que el diálogo mostrado, la imagen se amplía para llenar la superficie del diálogo.

```blocks
game.setDialogFrame(img`
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 9 9 9 9 9 9 9 9 9 9 9 9 9 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    `)
game.showLongText("Like my dialog border and background?", DialogLayout.Center)
```

### Cambiar el cursor del diálogo

El cursor del diálogo es un pequeño símbolo abajo a la derecha del marco del diálogo. Es una señal de que debes pulsar un botón para cerrar el diálogo. Puedes dibujar tu propia imagen de cursor y fijarla para tus diálogos con ``||game:fijar cursor del cuadro de diálogo a||``.

```blocks
game.setDialogCursor(img`
    f f f f f f f f f f f f f f f f 
    f f f f f f 5 5 5 5 5 f f f f f 
    f f f f f 5 5 f f f 5 5 f f f f 
    f f f f f 5 5 f f f 5 5 f f f f 
    f f f f f 5 f f f f f 5 f f f f 
    f f f f 5 5 f f f f f 5 5 f f f 
    f f f f 5 5 f f f f f 5 5 f f f 
    f f f f 5 5 5 5 5 5 5 5 5 f f f 
    f f f f 5 5 5 5 5 5 5 5 5 f f f 
    f f f f 5 f f f f f f f 5 f f f 
    f f f 5 5 f f f f f f f 5 5 f f 
    f f f 5 5 f f f f f f f 5 5 f f 
    f f f 5 f f f f f f f f f 5 f f 
    f f 5 5 f f f f f f f f f 5 5 f 
    f f 5 f f f f f f f f f f f 5 f 
    f f f f f f f f f f f f f f f f 
    `)
game.showLongText("Use my own dialog cursor image.", DialogLayout.Right)
```

### Ejemplo

El siguiente ejemplo sustituye los tres elementos de diálogo por defecto por elementos propios.

```blocks
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Once upon a time, dialogs only had default colors. Well, let's change that.", DialogLayout.Bottom)
})
game.setDialogTextColor(1)
game.setDialogCursor(img`
    . . . . 6 6 6 6 6 6 6 6 . . . . 
    . . 6 6 6 6 6 6 6 6 6 6 6 6 . . 
    . 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . 
    . 6 6 7 6 6 6 6 6 6 6 6 7 6 6 . 
    6 6 6 6 7 6 6 6 6 6 6 7 6 6 6 6 
    6 6 6 6 6 7 6 6 6 6 7 6 6 6 6 6 
    6 6 6 6 6 6 7 6 6 7 6 6 6 6 6 6 
    6 6 6 6 6 6 6 7 7 6 6 6 6 6 6 6 
    6 6 6 6 6 6 6 7 7 6 6 6 6 6 6 6 
    6 6 6 6 6 6 7 6 6 7 6 6 6 6 6 6 
    6 6 6 6 6 7 6 6 6 6 7 6 6 6 6 6 
    6 6 6 6 7 6 6 6 6 6 6 7 6 6 6 6 
    . 6 6 7 6 6 6 6 6 6 6 6 7 6 6 . 
    . 6 6 6 6 6 6 6 6 6 6 6 6 6 6 . 
    . . 6 6 6 6 6 6 6 6 6 6 6 6 . . 
    . . . . 6 6 6 6 6 6 6 6 . . . . 
    `)
game.setDialogFrame(img`
    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
    7 4 2 4 2 4 2 4 2 4 2 4 2 4 7 
    7 2 4 4 4 4 4 4 4 4 4 4 4 2 7 
    7 4 4 4 4 4 4 4 4 4 4 4 4 4 7 
    7 2 4 4 4 4 4 4 4 4 4 4 4 2 7 
    7 4 4 4 4 4 4 4 4 4 4 4 4 4 7 
    7 2 4 4 4 4 4 4 4 4 4 4 4 2 7 
    7 4 4 4 4 4 4 4 4 4 4 4 4 4 7 
    7 2 4 4 4 4 4 4 4 4 4 4 4 2 7 
    7 4 4 4 4 4 4 4 4 4 4 4 4 4 7 
    7 2 4 4 4 4 4 4 4 4 4 4 4 2 7 
    7 4 4 4 4 4 4 4 4 4 4 4 4 4 7 
    7 2 4 4 4 4 4 4 4 4 4 4 4 2 7 
    7 4 2 4 2 4 2 4 2 4 2 4 2 4 7 
    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
    `)
```
