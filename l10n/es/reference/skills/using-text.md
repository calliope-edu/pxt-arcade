## Usar texto en un juego

En distintos momentos de un juego tienes que darle mensajes o instrucciones al jugador. Puedes mostrar mensajes de texto en tu juego de varias formas.

### Mensajes de bienvenida

Un mensaje de bienvenida (splash) se usa como pantalla de título para presentar el juego. Una pantalla de bienvenida también puede tener, si quieres, una segunda línea de subtítulo. Cuando el jugador está listo, pulsa el botón **A** para empezar el juego.

```blocks
game.splash("My Screen Message")
```

La línea de subtítulo la añades ampliando el bloque con **(+)** y escribiendo la segunda línea de texto.

```blocks
game.splash("Star Quest", "Journey to new and distant galaxies!")
```

### Mostrar mensajes de texto más largos

Si tienes que interrumpir el juego y mostrarle información al jugador, usa un bloque ``||game:mostrar texto largo||``. Con él se muestra un texto más largo que un mensaje de bienvenida. Puedes elegir en qué parte de la pantalla aparece el mensaje: en un borde, en el centro o en toda la pantalla.

Las posiciones en las que puedes mostrar el texto son:

* abajo
* izquierda
* derecha
* arriba
* centro
* pantalla completa

Si el mensaje es demasiado largo para la zona de visualización, al pulsar el botón **A** se muestra el resto del texto. Cuando hayas leído el mensaje, al pulsar el botón **A** se cierra el texto y el juego continúa.

```blocks
game.showLongText("Did you see the UFO enter land to your left? Turn on your shields and arm the phasors", DialogLayout.Bottom)
```

### Ejemplo

Este ejemplo combina los dos bloques para mostrar texto. Primero se muestra una pantalla de bienvenida y después un mensaje de texto largo en cada posición de la pantalla. Pulsa el botón **A** para pasar al mensaje «siguiente».

```blocks
game.splash("Press (A) to begin testing text messages")
game.showLongText("This is text is at the bottom. Press the (A) button for the next message", DialogLayout.Bottom)
game.showLongText("This is text is at the left. Press the (A) button for the next message", DialogLayout.Left)
game.showLongText("This is text is at the right. Press the (A) button for the next message", DialogLayout.Right)
game.showLongText("This is text is at the top. Press the (A) button for the next message", DialogLayout.Top)
game.showLongText("This is text is in the center. Press the (A) button for the next message", DialogLayout.Center)
game.showLongText("This is text is full screen. Press the (A) button to end messages", DialogLayout.Full)
```
