# fijar salida

Elige si el sonido sale por el altavoz o por un pin.

```sig
music.setOutput(SoundOutputDestination.Speaker)
```
Si tu placa tiene un altavoz o pines de salida analógica, puedes reproducir sonidos por ellos. Con ``||music:fijar salida||``
eliges dónde se reproducen tus sonidos.

## #simnote
### ~hint
**Simulador**: ``||music:fijar salida||`` funciona en la @boardname@. Puede que en el simulador no funcione en todos los navegadores.
### ~

## Parámetros

* ``out``: aquí va la salida de sonido. Puedes elegir ``speaker`` (altavoz) o ``pin``.

## Ejemplo #example

Envía la salida de sonido a un pin de la @boardname@.

```blocks
music.setOutput(SoundOutputDestination.Pin)
music.playTone(
    music.noteFrequency(Note.Bb),
    music.beat(BeatFraction.Half)
)
```

## Véase también #seealso

[fijar pin de tono](/reference/music/set-pitch-pin)
