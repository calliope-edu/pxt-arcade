# tono de llamada

Toca un tono musical en el altavoz. El tono tiene una altura (frecuencia), tan aguda o grave como quieras.
El tono sigue sonando hasta que lo detengas.

```sig
music.ringTone(0);
```

## #simnote
### ~hint

#### Simulador

``||music:tono de llamada||`` funciona en la @boardname@. Puede que en el simulador no funcione en todos los navegadores.

### ~

El tono sigue sonando hasta que lo detengas con [``||music:detener todos los sonidos||``](/reference/music/stop-all-sounds).

## Parámetros

* ``frequency`` es un [número](/types/number) que indica
lo agudo o grave que es el tono. Este
número se da en **Hz** (**hercios**), una unidad de medida de la frecuencia (_altura del sonido_).

## Ejemplo #example

Toca un tono con la frecuencia base ``440``, pero cámbialo hacia arriba y hacia abajo en pasos de ``20`` hercios.

```blocks
let offset = 0
offset = -100
while (true) {
    while (offset < 100) {
        offset += 20
        music.ringTone(440 + offset)
        pause(300)
    }
    while (offset > -100) {
        offset += -20
        music.ringTone(440 + offset)
        pause(300)
    }
}
```

## Véase también #seealso

[silencio](/reference/music/rest), [reproducir tono](/reference/music/play-tone),
[tempo](/reference/music/tempo), [fijar tempo](/reference/music/set-tempo),
[cambiar tempo por](/reference/music/change-tempo-by)
