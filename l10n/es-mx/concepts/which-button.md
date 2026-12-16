# ¿Qué botón?

## {Introducción @unplugged}

La categoría ``||info:Información||`` tiene algunas propiedades que ayudan con situaciones típicas de los juegos. Por defecto, estas propiedades aparecen en la pantalla en cuanto se fijan. Así, quienes juegan a tu juego pueden ver fácilmente qué tal lo están haciendo.

## {Paso 1 @fullscreen}

Busca ``||info:marcar puntaje en 0||`` en ``||info:Información||`` y arrástralo dentro de ``||loops:al inicio||``.

Así el puntaje empieza en 0 al comienzo del juego. Fíjate: el puntaje aparece ahora arriba a la derecha de la pantalla.

```blocks
info.setScore(0)
```

## {Paso 2 @fullscreen}

Busca ``||info:fijar vidas en 3||`` en ``||info:Información||`` y arrástralo dentro de ``||loops:al inicio||``. Cambia el 3 por 5.

Así decides con cuántas vidas empieza un jugador. Las vidas aparecen arriba a la izquierda de la pantalla. Cuando el jugador se queda sin vidas, se acaba el juego.

```blocks
info.setScore(0)
info.setLife(5)
```

## {Paso 3 @fullscreen}

Busca ``||info:iniciar cuenta atrás 10 (s)||`` en ``||info:Información||`` y arrástralo dentro de ``||loops:al inicio||``.

Así empieza una cuenta regresiva de 10 segundos. Cuando termina, se acaba el juego. Además, aparece un temporizador grande arriba en la pantalla para que el jugador sepa que tiene que darse prisa.

```blocks
info.setScore(0)
info.setLife(5)
info.startCountdown(10)
```

## {Paso 4 @fullscreen}

Busca ``||controller:cuando botón A presionado||`` en ``||controller:Controles||`` y arrástralo al área de trabajo.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {

})
info.setScore(0)
info.setLife(5)
info.startCountdown(10)
```

## {Paso 5 @fullscreen}

Busca ``||info:cambiar puntaje por 1||`` en ``||info:Información||`` y arrástralo dentro de ``||controller:cuando botón A presionado||``.

Ahora el puntaje del jugador sube uno cada vez que se pulsa el botón ``||controller:A||``. Pulsa el botón varias veces y mira hasta dónde llegas.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(1)
})
info.setScore(0)
info.setLife(5)
info.startCountdown(10)
```

## {Paso 6 @fullscreen}

Toma otro bloque ``||controller:cuando botón A presionado||`` y arrástralo al área de trabajo. Cambia ``||controller:A||`` por ``||controller:B||``.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(1)
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {

})
info.setScore(0)
info.setLife(5)
info.startCountdown(10)
```

## {Paso 7 @fullscreen}

Busca ``||info:cambiar vidas por -1||`` en ``||info:Información||`` y arrástralo dentro de ``||controller:cuando botón B presionado||``.

Ahora el jugador pierde una vida cuando pulsa el botón ``||controller:B||``. Púlsalo varias veces y mira cómo el contador de vidas baja hasta 0.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(1)
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeLifeBy(-1)
})
info.setScore(0)
info.setLife(5)
info.startCountdown(10)
```

## {¡Lo has conseguido! @fullscreen}

¡Enhorabuena, tu juego está terminado! Puede que sea sencillo (solo pierdes vidas si pulsas el botón equivocado), pero puedes combinar estos bloques con otros, por ejemplo con eventos de superposición de sprites. Así puedes crear juegos en los que los jugadores reciben premios o castigos según lo bien que lo hagan.
