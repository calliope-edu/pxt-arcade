# Música

¡Haz música! Reproduce canciones, melodías, sonidos y tonos.

## Reproducir música

Usa el bloque `||music:reproducir||` para reproducir una canción compuesta por ti, una melodía corta o un sonido integrado.

```cards
music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.UntilDone)
```

### Reproducir una canción

```block
music.play(music.createSong(hex`0078000408020200001c00010a006400f40164000004000000000000000000000000000500000430000400080001220c001000012514001800011e1c00200001222400280001252c003000012934003800012c3c004000011e03001c0001dc00690000045e010004000000000000000000000564000104000330000400080001290c001000011e1400180001251c002000012924002800011b2c003000012234003800011e3c0040000129`), music.PlaybackMode.UntilDone)
```

### Reproducir una melodía

```block
music.play(music.stringPlayable("D F E A E A C B ", 120), music.PlaybackMode.UntilDone)
```

### Reproducir un sonido integrado

```block
music.play(music.melodyPlayable(music.wawawawaa), music.PlaybackMode.UntilDone)
```

### Reproducir un efecto de sonido

```blocks
music.play(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
```

## Efectos de sonido

```cards
music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear)
music.randomizeSound(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear))
```

## Sonido

```cards
music.ringTone(0)
music.rest(0)
music.noteFrequency(Note.C)
music.beat(BeatFraction.Whole)
music.tempo()
music.changeTempoBy(20)
music.setTempo(120)
music.setVolume(0)
music.stopAllSounds()
```

## Véase también

[reproducir](/reference/music/play), [canción](/reference/music/create-song), [melodía](/reference/music/string-playable), [tono](/reference/music/tone-playable), [crear efecto de sonido](/reference/music/create-sound-effect), [variar al azar](/reference/music/randomize-sound), [tono de llamada](/reference/music/ring-tone), [silencio](/reference/music/rest), [pulso](/reference/music/beat), [tempo](/reference/music/tempo), [cambiar tempo por](/reference/music/change-tempo-by), [fijar tempo](/reference/music/set-tempo), [fijar volumen](/reference/music/set-volume), [detener todos los sonidos](reference/music/stop-all-sounds)
