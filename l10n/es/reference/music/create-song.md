# create Song

Crea una canción a partir de las notas de uno o varios instrumentos musicales.

```sig
music.createSong(hex`00780004080200`)
```

Una canción se compone en el editor de canciones con notas de distintos instrumentos. El [editor de canciones](/reference/music/song-editor) aparece cuando haces clic en la ventana del pentagrama del bloque ``||music:canción||``.

```block
music.createSong(hex`0078000408020200001c00010a006400f40164000004000000000000000000000000000500000430000400080001220c001000012514001800011e1c00200001222400280001252c003000012934003800012c3c004000011e03001c0001dc00690000045e010004000000000000000000000564000104000330000400080001290c001000011e1400180001251c002000012924002800011b2c003000012234003800011e3c0040000129`)
```

El editor de canciones tiene una clave de sol (`Treble`) y una clave de fa (`Bass`) con las que compones tu música con las notas de los instrumentos elegidos. Puedes ajustar el `tempo` y añadir compases al pentagrama de la ventana del editor. Cuando terminas, la canción se guarda como datos generales en el parámetro **buffer**.

## Parámetros

* **buffer**: los datos con las notas que toca cada instrumento en la canción.

## Devuelve

* un objeto [reproducible](/types/playable) con las notas de **buffer**.

## Ejemplo #example

Reproduce una canción compuesta en el editor de canciones.

```blocks
music.play(music.createSong(hex`0078000408020200001c00010a006400f40164000004000000000000000000000000000500000430000400080001220c001000012514001800011e1c00200001222400280001252c003000012934003800012c3c004000011e03001c0001dc00690000045e010004000000000000000000000564000104000330000400080001290c001000011e1400180001251c002000012924002800011b2c003000012234003800011e3c0040000129`), music.PlaybackMode.UntilDone)
```

## Véase también #seealso

[tone playable](/reference/music/tone-playable),
[string playable](/reference/music/string-playable),
[melody playable](/reference/music/melody-playable),
[editor de canciones](/reference/music/song-editor)
