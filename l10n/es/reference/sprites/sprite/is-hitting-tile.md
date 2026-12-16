# choca con la tesela

Comprueba si el objeto ha tocado una tesela de pared o no.

```sig
sprites.create(null).isHittingTile(CollisionDirection.Left)
```

La función comprueba si el objeto está tocando ahora una tesela de pared por uno de sus cuatro lados. Si el objeto toca la tesela de pared, se devuelve `true`.

El objeto tiene que estar en movimiento (una velocidad ``vx`` o ``vy`` distinta de `0`) antes de comprobar si toca una tesela. Si no, se devuelve `false` aunque el objeto esté tocando la tesela de pared.

## Parámetros

* **direction**: la dirección en la que se comprueba si hay un choque con la pared: ``left``, ``right``, ``top`` o ``bottom``

## Devuelve

* un valor [booleano](/types/boolean) que es `true` si el objeto toca una tesela de pared, o `false` si no toca ninguna tesela de pared.

## Ejemplo

Construye en el escenario un muro de ladrillos con teselas. Envía un objeto flecha hacia el muro. Cuando el objeto choque con el muro, envíalo de vuelta en la dirección contraria.

```blocks
let flipImage: Image = null
let miSprite: Sprite = null
scene.setTile(2, img`
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 f 2 1 
1 2 2 f 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 f 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 f 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 f 2 2 2 f 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 f 2 2 2 2 2 2 2 2 f 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
1 2 2 2 2 2 2 f 2 2 2 2 f 2 2 1 
1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 
`, true)
scene.setTileMap(img`
. . . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. 2 . . . . . . . . 
. . . . . . . . . . 
`)
flipImage = img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . 5 5 5 5 5 5 . . . . . 
. . . 5 5 5 5 5 5 5 . . . . . . 
. . 5 5 5 5 5 5 5 . . . . . . . 
. 5 5 5 5 5 5 5 . . . . . . . . 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 5 5 5 5 . . . . . . . . 
. . 5 5 5 5 5 5 5 . . . . . . . 
. . . 5 5 5 5 5 5 5 . . . . . . 
. . . . . 5 5 5 5 5 5 . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`
miSprite = sprites.create(flipImage, SpriteKind.Player)
miSprite.vx = -50
game.onUpdate(function () {
    if (miSprite.isHittingTile(CollisionDirection.Left)) {
        flipImage.flipX()
        miSprite.vx = miSprite.vx * -1
    }
})
```

## Véase también #seealso

[tesela golpeada desde](/reference/sprites/sprite/tile-hit-from),
[al golpear una tesela](/reference/sprites/on-hit-tile)
