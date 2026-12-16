# play Melody

Reproduce una melodía corta compuesta en una cadena.

```sig
music.playMelody("", 120);
```

La melodía es una serie corta de notas en una cadena. Se reproduce a la velocidad que fijas con el valor **tempo**. La cadena de la melodía contiene una serie de notas con este formato:

``"E B C5 A B G A F "``

En el bloque ``||music:reproducir melodía||`` la melodía se muestra como símbolos de notas, que también aparecen en el editor de melodías.

```block
music.playMelody("E B C5 A B G A F ", 120);
```

Las melodías se suelen crear en el editor de melodías del bloque, para que se elijan notas válidas y la longitud de la melodía sea la correcta.

## Parámetros

* **melody**: una [cadena](/types/string) que contiene las notas de la melodía.
* **tempo**: un [número](/types/number) que indica a cuántos pulsos por minuto se reproduce la melodía.

## Ejemplo #example

Reproduce la melodía ``Mystery`` en bucle sin fin.

```blocks
forever(function () {
    music.playMelody("E F G F E G B C5 ", 120)
})
```

## Véase también #seealso

[fijar tempo](/reference/music/set-tempo), [play](/reference/music/melody/play), [play until done](/reference/music/melody/play-until-done)
