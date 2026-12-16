# reproducir

Reproduce una canción, una melodía, un tono o un efecto de sonido de una fuente de música reproducible.

```sig
music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.UntilDone)
```

La música puede ser un tono sencillo, una melodía o una canción. Cada una de estas fuentes de música se llama objeto [reproducible](/types/playable). El bloque ``||music:reproducir||`` puede recibir cualquiera de estos objetos reproducibles y reproducirlo como salida de sonido de tu juego.

La fuente de música más sencilla es un **tono**, una nota que suena durante un tiempo determinado:

```block
music.play(music.tonePlayable(262, music.beat(BeatFraction.Whole)), music.PlaybackMode.UntilDone)
```

Luego está la **melodía**, una serie de notas que se tocan a una velocidad determinada, el `tempo`. Puedes crear tu propia melodía o elegir una integrada para reproducirla:

```block
music.play(music.stringPlayable("D F E A E A C B ", 120), music.PlaybackMode.UntilDone)
music.play(music.melodyPlayable(music.magicWand), music.PlaybackMode.UntilDone)
```

El objeto reproducible más complejo es una **canción**. Las canciones se componen en el [editor de canciones](/reference/music/song-editor) con muchas notas de distintos instrumentos.

```block
music.play(music.createSong(hex`0078000408020200001c00010a006400f40164000004000000000000000000000000000500000430000400080001220c001000012514001800011e1c00200001222400280001252c003000012934003800012c3c004000011e03001c0001dc00690000045e010004000000000000000000000564000104000330000400080001290c001000011e1400180001251c002000012924002800011b2c003000012234003800011e3c0040000129`), music.PlaybackMode.UntilDone)
```

## Parámetros

* **toPlay**: el objeto reproducible o la fuente de música que se va a reproducir.
* **playbackMode**: el modo de reproducción, que decide cómo sigue el programa:
>* `hasta que termine`: reproduce la fuente de música de **toPlay** y espera a que la música termine antes de seguir con la siguiente parte del programa.
>* `en segundo plano`: reproduce la fuente de música de **toPlay**, pero sigue con el resto del programa antes de que la música termine.
>* `repetir en segundo plano`: reproduce la fuente de música de **toPlay**, pero sigue con el resto del programa antes de que la música termine. La música sigue sonando y, cuando acaba, vuelve a empezar desde la primera nota.

### ~ hint

#### ¡Detén la música!

Con el bloque ``||music:detener todos los sonidos||`` puedes detener cualquier música que esté sonando. Es útil cuando **playbackMode** está en `repetir en segundo plano` y quieres detener la música al cambiar de escena o reaccionar a un evento con otro sonido.

### ~

## Ejemplos #example

### Reproducir una melodía

Reproduce una melodía corta creada en el editor de melodías.

```blocks
music.play(music.stringPlayable("D F E A E A C B ", 120), music.PlaybackMode.UntilDone)
```

### Distintas fuentes de música, un bloque para todas

Pon 4 fuentes de música reproducibles distintas en un arreglo. Reprodúcelas una detrás de otra.

```blocks
let playables = [
music.tonePlayable(262, music.beat(BeatFraction.Whole)),
music.stringPlayable("D F E A E A C B ", 120),
music.melodyPlayable(music.baDing),
music.createSong(hex`0078000408020200001c00010a006400f40164000004000000000000000000000000000500000430000400080001220c001000012514001800011e1c00200001222400280001252c003000012934003800012c3c004000011e03001c0001dc00690000045e010004000000000000000000000564000104000330000400080001290c001000011e1400180001251c002000012924002800011b2c003000012234003800011e3c0040000129`)
]
for (let someMusic of playables) {
    music.play(someMusic, music.PlaybackMode.UntilDone)
    pause(500)
}
```

### Música en bucle

Reproduce una canción sencilla en segundo plano mientras un mono se mueve por la pantalla. Cuando el mono toque la burbuja del centro de la pantalla, detén la canción y reproduce un sonido de explosión.

```blocks
let bubble = sprites.create(img`
    . . . . . b b b b b b . . . . . 
    . . . b b 9 9 9 9 9 9 b b . . . 
    . . b b 9 9 9 9 9 9 9 9 b b . . 
    . b b 9 d 9 9 9 9 9 9 9 9 b b . 
    . b 9 d 9 9 9 9 9 1 1 1 9 9 b . 
    b 9 d d 9 9 9 9 9 1 1 1 9 9 9 b 
    b 9 d 9 9 9 9 9 9 1 1 1 9 9 9 b 
    b 9 3 9 9 9 9 9 9 9 9 9 1 9 9 b 
    b 5 3 d 9 9 9 9 9 9 9 9 9 9 9 b 
    b 5 3 3 9 9 9 9 9 9 9 9 9 d 9 b 
    b 5 d 3 3 9 9 9 9 9 9 9 d d 9 b 
    . b 5 3 3 3 d 9 9 9 9 d d 5 b . 
    . b d 5 3 3 3 3 3 3 3 d 5 b b . 
    . . b d 5 d 3 3 3 3 5 5 b b . . 
    . . . b b 5 5 5 5 5 5 b b . . . 
    . . . . . b b b b b b . . . . . 
    `, SpriteKind.Player)
let monkey = sprites.create(img`
    . . . . f f f f f . . . . . . . 
    . . . f e e e e e f . . . . . . 
    . . f d d d d e e e f . . . . . 
    . c d f d d f d e e f f . . . . 
    . c d f d d f d e e d d f . . . 
    c d e e d d d d e e b d c . . . 
    c d d d d c d d e e b d c . f f 
    c c c c c d d d e e f c . f e f 
    . f d d d d d e e f f . . f e f 
    . . f f f f f e e e e f . f e f 
    . . . . f e e e e e e e f f e f 
    . . . f e f f e f e e e e f f . 
    . . . f e f f e f e e e e f . . 
    . . . f d b f d b f f e f . . . 
    . . . f d d c d d b b d f . . . 
    . . . . f f f f f f f f f . . . 
    `, SpriteKind.Enemy)
monkey.setBounceOnWall(true)
monkey.x = scene.screenWidth()
monkey.setVelocity(50, 40)
music.play(music.stringPlayable("C5 A B G A F A C5 ", 120), music.PlaybackMode.LoopingInBackground)
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite, otroSprite) {
    music.stopAllSounds()
    sprites.destroy(sprite, effects.blizzard, 500)
    music.play(music.melodyPlayable(music.zapped), music.PlaybackMode.UntilDone)
})
```
### Reproducir un efecto de sonido

Reproduce durante `5` segundos un efecto de sonido de onda senoidal.

```blocks
music.play(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
```

## Véase también #seealso

[tono](/reference/music/tone-playable),
[melodía](/reference/music/string-playable),
[sonido](/reference/music/melody-playable),
[canción](/reference/music/create-song),
[detener todos los sonidos](/reference/music/stop-all-sounds),
[editor de canciones](/reference/music/song-editor),
[crear efecto de sonido](/reference/music/create-sound-effect)
