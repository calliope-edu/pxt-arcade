# detener todos los sonidos

Detén todos los sonidos que están sonando y todos los que esperan para sonar.

```sig
music.stopAllSounds()
```

Si reproduces sonidos o efectos de sonido varias veces, los sonidos pedidos más tarde tienen que esperar a que terminen los anteriores. Con ``||music:detener todos los sonidos||`` puedes detener el sonido que está sonando y todos los que esperan.

## #simnote
### ~hint

#### Simulador

``||music:detener todos los sonidos||`` funciona en la @boardname@. Puede que en el simulador no funcione en todos los navegadores.

### ~

## Ejemplo #example

Toca un tono, pero detenlo enseguida.

```blocks
let freq = music.noteFrequency(Note.C);
music.playTone(freq, 1000)
music.stopAllSounds()
```

## Véase también #seealso

[reproducir melodía](/reference/music/play-melody), [reproducir](/reference/music/melody/play),
[reproducir tono](/reference/music/play-tone)
