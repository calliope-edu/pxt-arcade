# Modo multijugador con Jacdac

Juega en pareja: conecta dos Calliope mini con GameKit mediante un **cable Jacdac**. Un Calliope mini ejecuta el juego y el segundo se convierte en el control del **jugador 2**.

![Cable Jacdac](/static/libs/jacdac-multiplayer.png)

## Cómo funciona

1. Carga el **mismo programa** en los dos Calliope mini. La extensión lo comprueba: si en el otro Calliope mini hay otro juego, en lugar de la pregunta para jugar juntos aparece un momento el mensaje **"Anderes Spiel erkannt"** (otro juego detectado).
2. Conecta los dos aparatos por sus **conectores Jacdac** con un cable Jacdac.
3. En las dos pantallas aparece la pregunta **"Calliope mini erkannt! Mitspielen?"** (¡Calliope mini detectado! ¿Jugar juntos?).
4. Pulsa **A = Ja** (sí) en **uno** de los dos aparatos. Ese aparato se convierte en el control y muestra **"Verbunden – Du bist Spieler 2"** (conectado, eres el jugador 2).
5. En el otro aparato el juego sigue. Allí manejas al **jugador 1**, y el control maneja al **jugador 2**.

Con **B = Nein** (no), cada aparato sigue con su propio juego.

## ~ hint

**Solo una pantalla muestra el juego.** El juego se ejecuta en el aparato en el que nadie ha pulsado "Ja". El control solo muestra si está conectado, a no ser que uses el bloque **reflejar pantalla en jugador 2** (mira más abajo).

## ~

## El jugador 2 en tu programa

Para manejar, la extensión no necesita bloques propios (sus bloques para la segunda pantalla están más abajo). Al jugador 2 lo programas con los bloques normales de **Controles** para el **jugador 2**: todo lo que se pulsa en el control llega al juego como botón del jugador 2.

```cards
controller.player2.moveSprite(null)
controller.player2.onButtonEvent(ControllerButton.A, ControllerButtonEvent.Pressed, function () {})
controller.player2.isPressed(ControllerButton.A)
controller.player2.onEvent(ControllerEvent.Connected, function () {})
```

Se envían los botones de dirección y también **A** y **B**. El botón de **menú** se queda en el control.

## Ejemplo: dos personajes #example

El jugador 1 maneja el personaje rojo y el jugador 2, en el segundo Calliope mini, el verde. Con **A**, cada personaje dice "¡Hola!". En cuanto el control está conectado, aparece un mensaje.

```blocks
let rot = sprites.create(img`
    . . 2 2 2 2 . .
    . 2 2 2 2 2 2 .
    2 2 1 2 2 1 2 2
    2 2 2 2 2 2 2 2
    2 2 2 2 2 2 2 2
    2 2 1 1 1 1 2 2
    . 2 2 2 2 2 2 .
    . . 2 2 2 2 . .
`, SpriteKind.Player)
let gruen = sprites.create(img`
    . . 7 7 7 7 . .
    . 7 7 7 7 7 7 .
    7 7 1 7 7 1 7 7
    7 7 7 7 7 7 7 7
    7 7 7 7 7 7 7 7
    7 7 1 1 1 1 7 7
    . 7 7 7 7 7 7 .
    . . 7 7 7 7 . .
`, SpriteKind.Player)
rot.setPosition(50, 60)
gruen.setPosition(110, 60)
rot.setStayInScreen(true)
gruen.setStayInScreen(true)
controller.moveSprite(rot)
controller.player2.moveSprite(gruen)
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    rot.sayText("¡Hola!", 500)
})
controller.player2.onButtonEvent(ControllerButton.A, ControllerButtonEvent.Pressed, function () {
    gruen.sayText("¡Hola!", 500)
})
controller.player2.onEvent(ControllerEvent.Connected, function () {
    game.splash("¡Ya está el jugador 2!")
})
```

## Ejemplo: cuando el jugador 2 desconecta el cable

Si ya no llegan datos del control, al poco tiempo el juego suelta todos los botones del jugador 2 para que su personaje se quede quieto. Solo después de unos 6 segundos sin conexión el juego avisa de que el jugador 2 ya no está conectado. Así, los cortes cortos en el cable no provocan una desconexión.

```blocks
controller.player2.onEvent(ControllerEvent.Disconnected, function () {
    game.splash("El jugador 2 se ha ido", "¡Revisa el cable!")
})
```

El control muestra **"Verbindung getrennt"** (conexión perdida). Con **B** se reinicia y vuelve a su propio juego.

## ~ hint

**Consejos**

* **Alimentación:** cada Calliope mini necesita su propia alimentación (USB o pilas). El cable Jacdac no da corriente a un segundo GameKit.
* **Dos jugadores:** el modo multijugador conecta exactamente **dos** Calliope mini.
* **Volver a conectar:** si se eligió "Nein", reinicia los dos Calliope mini para que vuelva a aparecer la pregunta.
* **Cable:** los dos conectores Jacdac del Calliope mini funcionan igual; puedes usar cualquiera.
* **No mezclar:** no uses esta extensión y la extensión normal de **Jacdac** en el mismo proyecto.

## ~

## Reflejar la pantalla en el jugador 2

Con este bloque (categoría **Controles**, grupo **Multijugador**) el Calliope mini del jugador 2 también muestra el juego. Ponlo en **al iniciar**:

```blocks
jacdac.multiplayer.mirrorScreen()
```

El anfitrión envía su imagen por el cable Jacdac, pero solo las partes que han cambiado desde la última vez. En teoría caben unas **4 a 5 imágenes completamente nuevas por segundo** por el cable. Si cambia poco (un personaje anda sobre un fondo quieto), la imagen del jugador 2 es mucho más fluida. En juegos con fondo que se desplaza o con muchas partes en movimiento, la segunda pantalla va a tirones. El anfitrión envía solo lo que puede, y los botones del jugador 2 siguen llegando al instante.

El juego sigue ejecutándose solo en el anfitrión. El segundo Calliope mini muestra la imagen reflejada y a la vez es el control: sus botones manejan al **jugador 2** en el juego, igual que sin reflejar. Así que al jugador 2 lo programas como arriba, con los bloques de Controles para el **jugador 2**.

**Mostrar la tasa de imágenes:** pulsa el botón **MENU** en el Calliope mini del jugador 2. Arriba ves los paquetes recibidos por segundo y cuántas imágenes completas serían. Vuelve a pulsar **MENU** para ocultarlo.

## Enviar el campo de juego al jugador 2

Más fluido que reflejar: con este bloque (categoría **Controles**, grupo **Multijugador**) el anfitrión no envía la imagen terminada, sino lo que hay en el campo de juego. Ponlo en **al iniciar**:

```blocks
jacdac.multiplayer.sendPlayfield()
```

Con eso, el Calliope mini del jugador 2 reconstruye los objetos, el mapa de teselas, la cámara, el fondo, **los puntos y las vidas del jugador 1** y los bocadillos de texto, y los dibuja él mismo. En cada imagen solo pasan posiciones por el cable; cada imagen y cada tesela se envía una sola vez. Por eso la imagen sigue fluida incluso en juegos con desplazamiento. El juego sigue ejecutándose solo en el anfitrión, y el aparato del jugador 2 maneja como siempre al **jugador 2**.

Si el anfitrión muestra algo que no es el campo de juego (por ejemplo **game.splash**, un diálogo o "Game Over"), esa imagen se refleja como con el bloque de reflejar.

## ~ hint

**No se transmiten:** efectos de partículas, imágenes que el propio juego dibuja en la pantalla, capas de fondo (paralaje) ni los puntos y vidas del **jugador 2**. Para el jugador 2, envía los puntos con los bloques de valores (mira más abajo).

## ~

## Enviar valores al jugador 2

Con estos bloques construyes tú mismo la vista del jugador 2. El anfitrión envía números con nombre, por ejemplo la posición de la pelota. Cuando el aparato del jugador 2 se une, crea sus propios objetos y los mueve a los valores recibidos. Un valor se envía en cuanto cambia y se repite de forma regular.

```cards
jacdac.multiplayer.sendValue("x", 0)
jacdac.multiplayer.onValue("x", function (value) {})
jacdac.multiplayer.receivedValue("x")
jacdac.multiplayer.onStartAsGuest(function () {})
jacdac.multiplayer.isGuest()
```

Como en los dos Calliope mini se ejecuta **el mismo programa**, los dos lados están en el mismo proyecto: **al iniciar como jugador 2** solo se ejecuta en el aparato del jugador 2, y **es el jugador 2** distingue los dos aparatos dentro de los bucles. La pantalla "Verbunden – Du bist Spieler 2" no aparece en cuanto usas **al iniciar como jugador 2**.

## Ejemplo: pelota en las dos pantallas

```blocks
let ball2: Sprite = null
let ball = sprites.create(img`
    . 5 5 .
    5 5 5 5
    5 5 5 5
    . 5 5 .
`, SpriteKind.Projectile)
ball.setVelocity(50, 35)
ball.setBounceOnWall(true)
game.onUpdate(function () {
    jacdac.multiplayer.sendValue("x", ball.x)
    jacdac.multiplayer.sendValue("y", ball.y)
    jacdac.multiplayer.sendValue("score 2", info.player2.score())
})
jacdac.multiplayer.onStartAsGuest(function () {
    ball2 = sprites.create(img`
        . 5 5 .
        5 5 5 5
        5 5 5 5
        . 5 5 .
    `, SpriteKind.Projectile)
})
jacdac.multiplayer.onValue("score 2", function (value) {
    info.player2.setScore(value)
})
game.onUpdate(function () {
    if (jacdac.multiplayer.isGuest() && ball2) {
        ball2.setPosition(jacdac.multiplayer.receivedValue("x"), jacdac.multiplayer.receivedValue("y"))
    }
})
```

El valor "score 2" también muestra cómo transmitir los puntos del jugador 2 con **enviar el campo de juego al jugador 2**: los bloques de valores funcionan además del campo de juego.

## ~ hint

**Memoria:** los juegos multijugador con objetos, colisiones y puntos suelen ser demasiado grandes para transferirlos por Bluetooth. Entonces el editor los prepara automáticamente para transferirlos con el cable USB (mira [Sin Bluetooth](/reference/usb-only)). **Enviar el campo de juego al jugador 2** necesita unos 18 KB, los bloques de valores unos 5 KB.

## ~

## Para avanzados: el juego en las dos pantallas

Lo que hacen los bloques de valores también funciona en **JavaScript** con un paquete de datos propio: el anfitrión envía de forma regular un pequeño **estado del juego** (por ejemplo posiciones y puntos, hasta unos 200 bytes), y el invitado dibuja con él su propia vista.

```typescript-ignore
// Anfitrión: enviar el estado unas 10-20 veces por segundo
const state = Buffer.create(4)
state[0] = info.score()
jacdac.multiplayer.sendGameState(state)

// Invitado: recibir el estado ...
let punkte = 0
jacdac.multiplayer.onGameState(function (data) {
    punkte = data[0]
})
// ... y en lugar de "Verbunden", dibujar cada imagen uno mismo
jacdac.multiplayer.setGuestRenderer(function (target) {
    target.fill(9)
    target.printCenter("Puntos: " + punkte, 50, 1)
})
```

`jacdac.multiplayer.isGuest()` te dice si tu aparato es ahora el invitado. Toda la lógica del juego se ejecuta siempre en el anfitrión; el invitado solo sigue enviando sus botones.

## Detalles técnicos

Jacdac es un bus que usa una sola línea de datos (en el Calliope mini V3, en el pin **P12**). Cada aparato se anuncia allí de forma regular. El control envía cada 100 milisegundos el estado completo de sus botones, y además al instante cuando algo cambia, incluido un contador para cada pulsación. Así no se pierde ni una pulsación muy corta aunque un paquete de datos se pierda en el cable.

## Véase también

[Controles](/reference/controller),
[Jacdac](https://jacdac.github.io/jacdac-docs/)

```package
jacdac-multiplayer
```
