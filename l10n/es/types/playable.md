# playable

El objeto de datos **playable** ofrece un formato común para reproducir tonos, melodías y canciones. Aunque estas fuentes de música se crean de formas distintas, todas se convierten en objetos reproducibles, de modo que se usa un único método para [reproducirlas](/refernece/music/play).

## Fuentes de música para objetos reproducibles

Con los siguientes bloques se crean fuentes de música reproducibles:

### Tono

Un tono es una nota musical o una frecuencia de sonido con una duración. La duración se suele indicar como la longitud de un `beat` (pulso).

```block
music.tonePlayable(262, music.beat(BeatFraction.Whole))
```

### Melodía

Las melodías son una secuencia de notas y un tempo al que se tocan.

```block
music.stringPlayable("D F E A E A C B ", 120)
```

### Sonido integrado

Un sonido integrado es una melodía sencilla que ya está compuesta para ti. Hay varios para elegir.

```block
music.melodyPlayable(music.baDing)
```

### Canción

Las canciones son fuentes de música complejas con muchas notas de distintos instrumentos. Las canciones se crean en el editor de canciones.

```block
music.createSong(hex`0078000408020200001c00010a006400f40164000004000000000000000000000000000500000430000400080001220c001000012514001800011e1c00200001222400280001252c003000012934003800012c3c004000011e03001c0001dc00690000045e010004000000000000000000000564000104000330000400080001290c001000011e1400180001251c002000012924002800011b2c003000012234003800011e3c0040000129`)
```

## Reproducir la música

En tus programas puedes usar simplemente los bloques ``||music:reproducir||`` para cualquier objeto reproducible. Por ejemplo, este para un tono:

```block
music.play(music.tonePlayable(262, music.beat(BeatFraction.Whole)), music.PlaybackMode.UntilDone)
```

O este para una canción:

```block
music.play(music.createSong(hex`0078000408020200001c00010a006400f40164000004000000000000000000000000000500000430000400080001220c001000012514001800011e1c00200001222400280001252c003000012934003800012c3c004000011e03001c0001dc00690000045e010004000000000000000000000564000104000330000400080001290c001000011e1400180001251c002000012924002800011b2c003000012234003800011e3c0040000129`), music.PlaybackMode.UntilDone)
```

## Ejemplo #example

Pon 4 fuentes de música reproducibles distintas en un arreglo. Reprodúcelas una tras otra.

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

## Véase también #seealso

[reproducir](/reference/music/play), [tono reproducible](/reference/music/tone-playable),
[cadena reproducible](/reference/music/string-playable), [melodía reproducible](/reference/music/melody-playable),
[crear canción](/reference/music/create-song)
