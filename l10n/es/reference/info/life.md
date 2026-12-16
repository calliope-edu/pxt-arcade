# vidas

Obtiene el número de vidas del jugador.

```sig
info.life()
```

Tu programa tiene un contador de vidas con el que puedes llevar la cuenta de las vidas que le quedan a un jugador en tu juego.

## Devuelve

* un [número](/types/number) que es el número actual de vidas.

## Ejemplo #example

Dale al jugador un bonus de `1000` puntos cuando llegue a `9` vidas.

### Un jugador

```blocks
let giveBonus = true

if (info.life() > 8) {
    if (giveBonus) {
        info.changeScoreBy(1000)
        giveBonus = false
    }
}
```

### Multijugador

```blocks
let giveBonus = true

if (info.player2.life() > 8) {
    if (giveBonus) {
        info.player2.changeScoreBy(1000)
        giveBonus = false
    }
}
```

## Véase también #seealso

[fijar vidas](/reference/info/set-life),
[cambiar vidas](/reference/info/change-life-by)
