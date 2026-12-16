# fijar volumen

Fija el volumen del sintetizador de sonido.

El volumen del sintetizador controla el
nivel del sonido que se reproduce en la salida de sonido actual de la placa (altavoz o pin).

```sig
music.setVolume(128)
```

## #simnote
### ~hint

#### Simulador

``||music:fijar volumen||`` funciona en la @boardname@. Puede que en el simulador no funcione en todos los navegadores.

### ~

## Parámetros

* ``volume``: el volumen de los sonidos que se reproducen en la salida de sonido. El volumen es un [número](/types/number) entre `0` para silencio y `255` para el sonido más fuerte.

## Ejemplo #example

Baja un poco el volumen del sintetizador.

```blocks
music.setVolume(50)
let freq = music.noteFrequency(Note.C);
music.playTone(freq, 1000)
```

## Véase también #seealso

[reproducir tono](/reference/music/play-tone)
