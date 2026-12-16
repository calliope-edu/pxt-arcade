# note Frequency

Obtén la frecuencia de una nota musical.

```sig
music.noteFrequency(Note.C)
```

## Parámetros

* ``name`` es el nombre de la **nota** cuya frecuencia quieres obtener.

## Devuelve

* un [número](/types/number) que es la frecuencia (en [hercios](https://wikipedia.org/wiki/Hertz))
de la nota elegida.

## Ejemplo #example

Reproduce durante un segundo la nota 'C' (do), haz una pausa de un segundo y luego reproduce durante un segundo la nota 'A' (la).

```blocks
music.playTone(music.noteFrequency(Note.C), 1000)
music.rest(1000)
music.playTone(music.noteFrequency(Note.A), 1000)
```
## Véase también #seealso

[reproducir tono](/reference/music/play-tone), [tono de llamada](/reference/music/ring-tone),
[silencio](/reference/music/rest), [tempo](/reference/music/tempo),
[cambiar tempo por](/reference/music/change-tempo-by)
