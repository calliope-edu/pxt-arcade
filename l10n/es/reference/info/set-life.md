# fijar vidas

Fija el número de vidas del jugador en este valor.

```sig
info.setLife(0)
```

Tu programa tiene un contador de vidas que puedes fijar para llevar la cuenta de las vidas que le quedan a un jugador en tu juego.

## Parámetros

* **score**: un [número](/types/number) al que se fija el contador de vidas.

## Ejemplo #example

Fija el número de vidas del jugador en `9` antes de empezar el juego.

### Un jugador

```blocks
info.setLife(9)
```

### Multijugador

```blocks
info.player2.setLife(9)
```

## Véase también #seealso

[cambiar vidas](/reference/info/change-life-by)
