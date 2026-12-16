# fijar volumen del altavoz

Fija el volumen del altavoz de la placa.

```sig
music.setSpeakerVolume(128)
```

## #simnote
#### ~hint
**Simulador**: ``||music:fijar volumen del altavoz||`` funciona en la @boardname@. Puede que en el simulador no funcione en todos los navegadores.
#### ~

## Parámetros

* ``volume``: el volumen de los sonidos que se reproducen en el altavoz. El volumen es un [número](/reference/types)
entre `0` para silencio y `255` para el sonido más fuerte.

## Ejemplo #example

Baja un poco el volumen del altavoz.

```blocks
music.setSpeakerVolume(50)
music.playSound(music.sounds(Sounds.BaDing))
```

## Véase también #seealso

[reproducir sonido](/reference/music/play-sound), [sonidos](/reference/music/sounds)

