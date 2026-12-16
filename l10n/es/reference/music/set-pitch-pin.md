# fijar pin de tono

Elige en qué pin se toca el sonido cuando el sonido debe ir a un pin.

```sig
music.setPitchPin(pins.A3)
```
## #pins

Algunos pines de la @boardname@ pueden reproducir sonidos. Normalmente son los pines de salida analógica de la placa.
No todos los pines de tu placa son pines de salida o pueden reproducir sonidos.

## #simnote
### ~hint
**Simulador**: ``||music:fijar pin de tono||`` funciona en la @boardname@. Puede que en el simulador no funcione en todos los navegadores.
### ~

## Parámetros

* ``pin``: el pin en el que se toca el sonido cuando el sonido va a un pin.

## Ejemplo #example

Fija el pin de tono en ``A1``. Cambia la salida de sonido a ``pin`` y toca un tono.

```blocks
music.setOutput(SoundOutputDestination.Pin)
music.setPitchPin(pins.A1)

music.playTone(
    music.noteFrequency(Note.Bb),
    music.beat(BeatFraction.Half)
)
```

## Véase también #seealso

[fijar salida](/reference/music/set-output)

```package
music
```
