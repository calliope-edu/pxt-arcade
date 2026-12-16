# string Playable

Crea una melodía corta a partir de notas escritas en una cadena de texto.

```sig
music.stringPlayable("D F E A E A C B ", 120)
```

La **melodía** es una serie corta de notas escritas en una cadena de texto. La melodía se toca a la velocidad que indiques como **tempo**. La cadena de la melodía contiene una serie de notas con este formato:

``"E B C5 A B G A F "``

La melodía se muestra en el bloque ``||music:melodía||`` como símbolos de notas, que también aparecen en el editor de melodías.

```block
music.stringPlayable("E F G F E G B C5 ", 120)
```

Las melodías se suelen crear en el editor de melodías del bloque, para elegir notas válidas y tener la longitud de melodía correcta.

## Parámetros

* **melody**: una [cadena de texto](/types/string) que contiene las notas de la melodía.
* **tempo**: un [número](/types/number) que indica a cuántos pulsos por minuto se toca la melodía.

## Devuelve

* un objeto [reproducible](/types/playable) que contiene la **melodía** y el **tempo**.

## Ejemplo #example

Toca la melodía ``Mystery`` una y otra vez.

```blocks
music.play(music.stringPlayable("E F G F E G B C5 ", 120), music.PlaybackMode.LoopingInBackground)
```

## Véase también #seealso

[tone playable](/reference/music/tone-playable),
[melody playable](/reference/music/melody-playable)
