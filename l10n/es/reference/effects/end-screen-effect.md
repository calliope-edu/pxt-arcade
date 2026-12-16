# terminar efecto de pantalla

Termina la visualización de un efecto integrado en la pantalla.

```sig
effects.confetti.startScreenEffect()
```

Hay varios efectos integrados que puedes mostrar en la pantalla. Con este bloque detienes el efecto elegido si se está mostrando. En el editor de bloques puedes elegir un efecto de una lista dentro del bloque. 

## Ejemplo #example

Inicia los efectos ``blizzard`` y ``confetti`` en la pantalla. Espera 5 segundos y luego detén solo el efecto ``confetti``.

```blocks
effects.blizzard.startScreenEffect()
effects.confetti.startScreenEffect()
pause(5000)
effects.confetti.endScreenEffect()
```

## Véase también #seealso

[iniciar efecto de pantalla](/reference/scene/start-screen-effect)