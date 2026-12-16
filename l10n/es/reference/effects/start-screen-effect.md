# iniciar efecto de pantalla

Inicia la visualización de un efecto integrado en la pantalla.

```sig
effects.confetti.startScreenEffect()
```

Hay varios efectos integrados que puedes mostrar en la pantalla. Con este bloque inicias el efecto elegido. En el editor de bloques puedes elegir un efecto de una lista dentro del bloque.

## Ejemplo #example

Inicia el efecto ``blizzard`` en la pantalla. Espera 5 segundos y luego detén el efecto.

```blocks
effects.blizzard.startScreenEffect()
pause(5000)
effects.blizzard.endScreenEffect()
```

## Véase también #seealso

[terminar efecto de pantalla](/reference/scene/end-screen-effect)