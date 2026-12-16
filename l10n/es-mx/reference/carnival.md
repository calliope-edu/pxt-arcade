# Feria

## Uso

Esta extensión añade bloques con los que puedes crear tus propios juegos de feria en MakeCode Arcade: con pelotas para lanzar, funciones de temporizador adicionales y opciones adicionales para el final del juego.

* Preparar una pelota

```blocks
let myBall: Ball = null
myBall = carnival.create(assets.image`ball-yellow`, SpriteKind.Player)
myBall.setPosition(80, 90)
myBall.controlBallWithArrowKeys(true)
myBall.setIter(50)
myBall.setTraceMulti(carnival.Tracers.Full)
```

Este código prepara una pelota llamada myBall que puedes controlar con las teclas de flecha. Además verás una marca de trayectoria ajustada al 50 %.

* Fuerza variable

```blocks
let theTarget: Sprite = null
let throwBall: Ball = null
let myBall: Ball = null
scene.setBackgroundImage(assets.image`wildWest`)
myBall = carnival.create(assets.image`ball-yellow`, SpriteKind.Player)
myBall.setPosition(80, 90)
let barraEstado = statusbars.create(120, 6, StatusBarKind.Health)
barraEstado.setColor(5, 10)
barraEstado.setBarBorder(1, 1)
barraEstado.setPosition(80, 113)
let myBooth = sprites.create(assets.image`booth`, SpriteKind.Booth)
myBall.controlBallWithArrowKeys(true)
myBall.setIter(10)
myBall.setTraceMulti(carnival.Tracers.Cross)
myBall.variablePower(barraEstado, 30, 50, 100)
```

Este código añade al código anterior una barra de estado que muestra en todo momento la fuerza actual. La fuerza varía entre el 30 % y el 50 % de la fuerza máxima.

* Lanzar pelotas como proyectiles

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    throwBall = carnival.createProjectileBallFromSprite(assets.image`ball-blue`, myBall)
})
```

Este código crea una pelota como proyectil que se lanza desde la pelota madre con su ángulo y su fuerza.

* Temporizador

```blocks
carnival.startTimer()
```

Con esto inicias un temporizador que cuenta hacia arriba durante todo el juego o hasta que se vuelve a llamar a carnival.startTimer().

* Cuenta regresiva

```blocks
carnival.startCountdownGame(15, carnival.WinTypes.Timed)

```

Con esto inicias una cuenta regresiva; cuando termina, el juego acaba. Puedes elegir entre ganar, perder, mejor tiempo, máxima puntaje o multijugador.

* Juego

```blocks
    carnival.customGameOverExpanded("Great Job!", effects.confetti, music.powerUp, carnival.ScoreTypes.HScore, 0)
```

Con esto puedes mostrar tu propio mensaje de fin de juego en las condiciones que elijas.  Puedes cambiar el mensaje, el efecto de fondo, la música y el tipo de valoración (ganar, perder, tiempo, puntos o multijugador). También puedes pasar tu propia "puntaje" para valorar el éxito.

* Rótulo

```blocks
carnival.addLabelTo("Target Practice", carnival.Areas.Top, 4)
```

Con esto añades un rótulo a tu caseta de feria, en un lugar fijo arriba, en el centro o abajo de la zona de juego.

Fuente: [microsoft/arcade-carnival](https://github.com/microsoft/arcade-carnival/tree/v0.0.7) (v0.0.7)

```package
carnival
```
