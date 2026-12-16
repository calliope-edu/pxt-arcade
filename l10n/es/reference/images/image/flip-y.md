# voltear verticalmente

Voltea los píxeles verticalmente de un lado al otro.

```sig
image.create(0, 0).flipY()
```

Los píxeles de cada mitad de la imagen pasan a la otra mitad. Esto ocurre en dirección vertical. Se "reflejan" en una línea imaginaria que pasa en horizontal por el centro de la imagen. Así, en una imagen de 10 x 10, un píxel en la posición (3, 2) pasa a (3, 8), y el píxel que estaba al principio en (3, 8) pasa a (3, 2).

Si una imagen tiene un número impar de filas, la "línea central" pasa por una fila de píxeles. Cuando esos píxeles se "voltean", conservan su posición y no se mueven.

## Ejemplo #example

Voltea verticalmente una imagen de una flecha `3` veces.

```blocks
let showArrow: Sprite = null
let upArrow: Image = null
upArrow = img`
. . . a . . .
. . a a a . .
. a a . a a .
a a a . a a a
. . a . a . .
. . a . a . .
. . a . a . .
. . a . a . .
. . a . a . .
. . a . a . .
. . a . a . .
. . a a a . .
`
showArrow = sprites.create(upArrow)
for (let i = 0; i < 3; i++) {
    pause(500)
    upArrow.flipY()
}
```

## Véase también #seealso

[voltear horizontalmente](/reference/images/image/flip-x),
[desplazar](/reference/images/image/scroll)