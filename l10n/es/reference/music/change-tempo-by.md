# cambiar tempo por

Hace el [tempo](/reference/music/tempo) (la velocidad de una pieza musical)
más rápido o más lento en el valor indicado.

```sig
music.changeTempoBy(20)
```

## Simulador

Esta función solo funciona en la @boardname@ y en algunos navegadores.

## Parámetros

* ``bpm`` es un [número](/types/number) que indica cuánto
  cambian los bpm (pulsos por minuto, es decir, el número de pulsos por minuto
  de la música que toca la @boardname@).

## Ejemplo #example

Este programa hace la música 12 bpm más rápida.

```blocks
music.changeTempoBy(12)
```

Este programa hace la música 12 bpm _más lenta_.

```blocks
music.changeTempoBy(-12)
```

## Véase también #seealso

[reproducir tono](/reference/music/play-tone), [tono de llamada](/reference/music/ring-tone)
