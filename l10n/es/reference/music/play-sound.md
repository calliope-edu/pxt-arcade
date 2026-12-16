# reproducir sonido

Reproduce unas notas musicales que has guardado en un texto.

```sig
music.playSound('')
```

Tu programa no espera a que el sonido termine. La siguiente parte de tu programa empieza enseguida.

Las notas de tu sonido van en un [texto](/types/string). La página [**Componer sonidos**](/reference/music/composing-sounds)
te explica cómo crear un texto de sonido.

Además hay sonidos integrados que puedes usar. Son del tipo **Sounds**. Los sonidos integrados
los usas en lugar de tu propio texto de sonido con [``||music:Sounds||``](/reference/music/sounds), así:

```blocks
music.playSound(music.sounds(Sounds.JumpUp))
```

## #simnote
#### ~hint
**Simulador**: ``||music:reproducir sonido||`` funciona en la @boardname@. En el simulador puede que no funcione en todos los navegadores.
#### ~

## Parámetros

* ``sound``: un texto con las notas de un sonido que quieres reproducir. En
[Componer sonidos](/reference/music/composing-sounds) aprendes a crear el texto de sonido.

## Ejemplos #example

### Mi texto de sonido #ex1

Crea un texto de sonido con 5 notas. Reproduce el texto de sonido y termina el programa.

```blocks
let mySound = "g5:1 f e d c";
music.playSound(mySound);
```
### Reproduzco BaDing #ex2

Reproduce el sonido integrado llamado `BaDing`.

```blocks
music.playSound(music.sounds(Sounds.BaDing))
```

## Véase también #seealso

[reproducir sonido hasta terminar](/reference/music/play-sound-until-done), [Sounds](/reference/music/sounds),
[tempo](/reference/music/tempo), [fijar tempo](/reference/music/set-tempo),
[cambiar tempo por](/reference/music/change-tempo-by)

[Componer sonidos](/reference/music/composing-sounds)

```package
music
```
