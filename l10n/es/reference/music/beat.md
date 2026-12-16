# pulso

Obtén la duración de un pulso musical.

```sig
music.beat(BeatFraction.Whole)
```

## Parámetros

* ``fraction`` es la fracción de un pulso (BeatFraction.Whole, BeatFraction.Sixteenth, etc.)

## Devuelve

* un [número](/types/number) que indica la duración de la fracción de pulso en milisegundos (milésimas de segundo).

## Ejemplo #example

```blocks
music.playTone(Note.C, music.beat(BeatFraction.Quarter))
```

## Véase también #seealso

[reproducir tono](/reference/music/play-tone), [tono de llamada](/reference/music/ring-tone),
[silencio](/reference/music/rest), [fijar tempo](/reference/music/set-tempo),
[cambiar tempo por](/reference/music/change-tempo-by)
