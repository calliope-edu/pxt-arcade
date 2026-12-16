# Editor de canciones

Una canción está dentro del bloque ``||music:canción||``. La canción se crea y se edita con el editor de canciones, que se abre cuando haces clic en el campo de la canción del bloque.

```block
music.createSong(hex`00780004080200`)
```

Pero lo más habitual es ver el bloque ``||music:canción||`` como parte del bloque ``||music:reproducir||``.

```block
music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.UntilDone)
```

Al hacer clic en el campo de la canción se abre el editor de canciones. Si el bloque ``||music:canción||`` no contiene ninguna canción, el editor muestra una canción vacía.

![Ventana del editor de canciones](/static/reference/music/song-editor.png)

## JavaScript y Python

Si editas tu código en el espacio de trabajo de JavaScript o Python, aparece el símbolo de nota (♫) en el margen de la línea que contiene la función [createSong()](/reference/music/create-song), que equivale a ``||music:canción||``. Al hacer clic en este símbolo también se abre el editor de canciones.

```
   1   let miSprite = sprites.create(assets.image`myImage`, SpriteKind.Player)
♫  2   music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.InBackground)
   3   miSprite.startEffect(effects.confetti)
   4
```

## Pentagrama

Las notas de una canción se colocan en el **pentagrama**, una serie de líneas horizontales de grave a agudo. Las notas se colocan de izquierda a derecha en posiciones de la **cuadrícula**. La cuadrícula divide un **compás** y fija cuántas notas tiene el compás. Una cuadrícula de **1/8** tiene **8** posiciones de nota por compás. Si en una posición no hay ninguna nota, allí hay un silencio (no suena nada). Cuanto más arriba o más abajo pongas una nota en el pentagrama, más aguda o más grave sonará.

![Ventana del editor de canciones](/static/reference/music/staff-and-notes.png)

### Compases

Puedes cambiar la duración de la canción añadiendo o quitando compases. Con el ajuste **Measures** (compases) eliges cuánto dura tu canción. En este ejemplo los compases están en **4**, para añadir 2 compases más a la canción.

![Ventana del editor de canciones](/static/reference/music/more-measures.png)

### Clave de fa

También puedes poner notas en la **clave de fa**. Para ello, activa la opción **Show bass clef** (mostrar clave de fa). La clave de fa se muestra en el editor junto a la clave de sol estándar.

![Ventana del editor de canciones](/static/reference/music/bass-clef.png)

Las notas se añaden en la clave de fa igual que en la clave de sol.

### Cuadrícula

El número de posiciones de nota (divisiones) de cada compás se fija con el ajuste **Grid** (cuadrícula). Este ajuste indica el número de divisiones por compás como fracción de un compás. Este ejemplo usa una cuadrícula de 1/16, por eso se muestran 16 notas en el compás.

![Cuadrícula fijada en 1/16](/static/reference/music/sixteenth-grid.png)

### Ejemplo

Este ejemplo contiene una canción con notas en las dos claves y compases divididos en 1/8.

```blocks
let miSprite = sprites.create(img`
    ....................
    ....................
    ....................
    ....2222...2222.....
    ...222222.222222....
    ..222222222222222...
    ..222222222222222...
    ..222222222222222...
    ..222222222222222...
    ..222222222222222...
    ..222222222222222...
    ...2222222222222....
    ....22222222222.....
    .....222222222......
    ......2222222.......
    .......22222........
    ........222.........
    .........2..........
    .........2..........
    ....................
    `, SpriteKind.Player)
music.play(music.createSong(hex`0078000408040200001c00010a006400f401640000040000000000000000000000000005000004a30000000400012a04000800012708000c0001200c001000012410001400012a14001800012018001c00011d1c002000012020002400012724002800012a28002c0001252c003000012030003400012434003800012738003c00012a3c004000012740004400012044004800012548004c00012a4c005000012050005400012454005800021e2758005c00012a5c00600001206000640001276400680001246c007000012004001c00100500640000041e000004000000000000000000000000000a040004600000000400010804000800011208000c00010c0c001000011210001400010814001800011218001c00010c1c002000011220002400010824002800011228002c00010c2c003000011230003400010834003800011238003c00010c3c0040000112`), music.PlaybackMode.InBackground)
miSprite.startEffect(effects.confetti, 5000)
```

## Instrumentos

Puedes tocar notas con distintos **instrumentos**. Eliges un instrumento en la barra de instrumentos, arriba en la ventana del editor.

![Ventana del editor de canciones](/static/reference/music/instrument-bar.png)

Los instrumentos se representan con distintos iconos de personajes y suenan diferente con las mismas notas. Son instrumentos de MakeCode y no suenan exactamente como instrumentos típicos como el violín, el violonchelo, la batería o la guitarra.

![Ventana del editor de canciones](/static/reference/music/several-instruments.png)

Si quieres centrarte en las notas de un instrumento concreto, con la opción **Only show selected instrument** (mostrar solo el instrumento seleccionado) puedes ocultar un momento los demás instrumentos del pentagrama. Así es más fácil componer para un solo instrumento, porque solo se muestran las notas del instrumento seleccionado.

## Reproducir la canción

Mientras editas una canción, puedes reproducir la música que llevas compuesta, detenerla o repetirla en bucle. Además, con el ajuste **Tempo** puedes cambiar el tempo (pulsos por minuto) de la canción.

![Ventana del editor de canciones](/static/reference/music/play-controls.png)

## Véase también

[reproducir](/reference/music/play),
[crear canción](/reference/music/create-song)