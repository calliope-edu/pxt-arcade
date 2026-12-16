# silencio

Haz que el altavoz no suene durante un tiempo.

```sig
music.rest(400);
```

## #simnote
### ~hint

#### Simulador

``||music:silencio||`` funciona en la @boardname@. Puede que en el simulador no funcione en todos los navegadores.

### ~

## Parámetros

* ``ms`` es un [número](/types/number) que indica cuántos
  milisegundos debe hacer silencio la @boardname@. Un segundo son 1000
  milisegundos.

## Ejemplo #example

Toca la nota 'C' (do) durante un segundo y luego haz silencio un segundo. Y otra vez, y otra vez...

```blocks
let frequency = music.noteFrequency(Note.C)
while (true) {
    music.playTone(frequency, 1000)
    music.rest(1000)
}
```

## Véase también #seealso

[reproducir tono](/reference/music/play-tone), [tono de llamada](/reference/music/ring-tone),
[tempo](/reference/music/tempo), [fijar tempo](/reference/music/set-tempo),
[cambiar tempo por](/reference/music/change-tempo-by)
