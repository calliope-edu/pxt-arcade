# Eventos del navegador

Eventos del teclado y del mouse de la computadora en el que se ejecuta el juego.

Úsalos en juegos que se juegan **en el navegador** (simulador, enlaces compartidos): reacciona a cualquier tecla con **on key pressed**, comprueba con **is key pressed** si una tecla está pulsada, reacciona a los clics y movimientos del mouse u oculta el puntero del mouse.

## ~ hint

**Solo en el navegador.** El Calliope mini no tiene teclado ni mouse; en el dispositivo estos bloques no hacen nada. Para los botones del Calliope mini GameKit usa los bloques de **Controles**.

## ~

```blocks
browserEvents.Space.onEvent(browserEvents.KeyEvent.Pressed, function () {
    game.splash("Space!")
})
browserEvents.MouseLeft.onEvent(browserEvents.MouseButtonEvent.Pressed, function (x, y) {
    game.splash("Click at " + x + ", " + y)
})
```

```package
browser-events
```
