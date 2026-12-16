# tone Playable

Crea un tono musical que suena durante un tiempo determinado.

```sig
music.tonePlayable(262, music.beat(BeatFraction.Whole))
```

## Parámetros

* **note**: la frecuencia de la nota como [número](/types/number) en [hercios](https://wikipedia.org/wiki/Hertz) (lo agudo o grave que es el tono, también llamado _altura_). Si **note** es menor o igual que cero, no suena ningún tono.
* **duration**: el [número](/types/number) de milisegundos (milésimas de segundo) que dura el tono. Si **duration** es negativo o cero, el tono suena sin parar.

## Devuelve

* un objeto [reproducible](/types/playable) que contiene el tono.

## Ejemplo #example

Guarda la nota 'C' (do) en la variable `note` y toca esta nota durante 1000 milisegundos (un segundo).

```blocks
let note = music.noteFrequency(Note.C);
music.play(music.tonePlayable(note, music.beat(BeatFraction.Whole)), music.PlaybackMode.UntilDone)
```

## Véase también #seealso

[melody playable](/reference/music/melody-playable),
[string playable](/reference/music/string-playable)
