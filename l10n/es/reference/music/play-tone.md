# reproducir tono

Reproduce un tono musical en el altavoz durante un tiempo determinado.

```sig
music.playTone(Note.C, 10)
```

## #simnote
### ~hint

#### Simulador

``||music:reproducir tono||`` funciona en la @boardname@. En el simulador puede que no funcione en todos los navegadores.

### ~

## Parámetros

* ``frequency`` es el [número](/types/number) en [hercios](https://wikipedia.org/wiki/Hertz) (lo agudo o grave que es el tono, también llamado _altura_).
* ``ms`` es el [número](/types/number) de milisegundos (milésimas de segundo) que dura el tono.

## Valores especiales

* Si ``frequency`` es menor o igual que cero, el tono se detiene.
* Si ``ms`` es negativo o cero, el tono no se detiene y sigue pitando.

## Ejemplo #example

Guarda la nota 'C' (do) en la variable `freq` y reprodúcela durante 1000 milisegundos (un segundo).

```blocks
let freq = music.noteFrequency(Note.C);
music.playTone(freq, 1000)
```

## Véase también #seealso

[silencio](/reference/music/rest), [tono de llamada](/reference/music/ring-tone) , [tempo](/reference/music/tempo),
[fijar tempo](/reference/music/set-tempo), [cambiar tempo por](/reference/music/change-tempo-by)
