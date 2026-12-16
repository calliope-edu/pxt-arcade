# melody Editor

Muestra el editor de melodías y devuelve la cadena de la melodía compuesta.

```sig
music.melodyEditor("");
```

En bloques se muestra el editor de melodías y puedes crear una melodía con su interfaz. La melodía compuesta se devuelve como una cadena de melodía que puedes usar con **playMelody**.

Si no trabajas con bloques, se devuelve la cadena del parámetro **melody**.

## Parámetros

* **melody**: una [cadena](/types/string) que contiene las notas de la melodía actual.

## Devuelve

* una [cadena](/types/number) con la nueva melodía creada en el editor de melodías, o la cadena de **melody** si el editor de melodías no se muestra.

## Ejemplo #example

Cambia la melodía de **playMelody** con el editor de melodías.

```blocks
forever(function () {
    music.playMelody(music.melodyEditor("E F G F E G B C5 "), 120)
})
```

## Véase también #seealso

[reproducir melodía](/reference/music/play-melody)
