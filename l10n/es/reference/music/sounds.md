# sonidos

Obtén el texto de sonido de un sonido incorporado.

```sig
music.sounds(Sounds.BaDing)
```
Hay algunos sonidos incorporados que puedes reproducir, así no tienes que componerlo todo tú. Con
estos sonidos puedes hacer que las acciones con la @boardname@ resulten más interesantes.

## Parámetros

* ``name``: el nombre del sonido incorporado que quieres.

## Devuelve

* un [texto](/types/string) que contiene el sonido compuesto de un sonido incorporado.

## Ejemplo #example

Asigna a una variable el ``wand sound`` (sonido de varita mágica). Reproduce el sonido de la variable.

```blocks
let wandSound = music.sounds(Sounds.MagicWand); 
music.playSoundUntilDone(wandSound)
```

## Véase también #seealso

[reproducir sonido](/reference/music/play-sound)

[componer sonidos](/reference/music/composing-sounds)

```package
music
```
