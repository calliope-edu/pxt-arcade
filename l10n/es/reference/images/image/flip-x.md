# voltear horizontalmente

Voltea los píxeles horizontalmente de un lado al otro.

```sig
image.create(0, 0).flipX()
```

Los píxeles de cada mitad de la imagen pasan a la otra mitad. Esto ocurre en dirección horizontal. Se "reflejan" en una línea imaginaria que pasa en vertical por el centro de la imagen. Así, en una imagen de 10 x 10, un píxel en la posición (3, 4) pasa a (6, 4), y el píxel que estaba al principio en (6, 4) pasa a (3, 4).

Si una imagen tiene un número impar de columnas, la "línea central" pasa por una columna de píxeles. Cuando esos píxeles se "voltean", conservan su posición y no se mueven.

## Ejemplo #example

Voltea horizontalmente una imagen de una flecha `3` veces.

```blocks
let showArrow: Sprite = null
let leftArrow: Image = null
leftArrow = img`
. . . a . . . . . . . . . . 
. . a a . . . . . . . . . . 
. a a a a a a a a a a a a a 
a a . . . . . . . . . . . a 
. a a a a a a a a a a a a a 
. . a a . . . . . . . . . . 
. . . a . . . . . . . . . . 
`
showArrow = sprites.create(leftArrow)
for (let i = 0; i < 3; i++) {
    pause(500)
    leftArrow.flipX()
}
```

## Véase también #seealso

[voltear verticalmente](/reference/images/image/flip-y),
[desplazar](/reference/images/image/scroll)