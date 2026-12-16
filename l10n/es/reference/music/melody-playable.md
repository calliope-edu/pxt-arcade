# melody Playable

Crea una melodía reproducible a partir de una melodía integrada.

```sig
music.melodyPlayable(music.baDing)
```

Las melodías son una serie de notas que se tocan una detrás de otra. Hay varias melodías integradas que puedes reproducir en tus juegos. Una forma fácil de añadir música a tu juego es elegir una de las melodías integradas.

## Parámetros

* **melody**: una melodía integrada para la que se crea un objeto reproducible, por ejemplo `ba ding`, `magic wand` o `siren`.

## Devuelve

* un objeto [reproducible](/types/playable) que contiene la **melody** integrada.

## Ejemplo #example

Reproduce la melodía `magic wand` hasta que termine.

```blocks
music.play(music.melodyPlayable(music.magicWand), music.PlaybackMode.UntilDone)
```

## Véase también #seealso

[tone playable](/reference/music/tone-playable),
[string playable](/reference/music/string-playable)
