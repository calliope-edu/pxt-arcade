# tipo de tesela en

Comprueba si la tesela que está al lado de un sprite es la tesela que buscas.

```sig
sprites.create(null).tileKindAt(TileDirection.Right, null)
```

Una tesela al lado de un sprite se puede comparar con una tesela que buscas. Tú eliges la dirección en la que se comprueba si la tesela está al lado del sprite. Si la tesela en esa dirección es igual a la que buscas, se detecta en cuanto el sprite está a menos de la mitad de su tamaño en esa dirección.

## Parámetros

* **direction**: la dirección desde el sprite para comprobar la tesela: `left` (izquierda), `right` (derecha), `top` (arriba) o `bottom` (abajo).
* **tile**: una [imagen](/types/image) igual a la tesela que buscas.

## Devuelve

* un valor [booleano](/types/boolean) que es `true` (verdadero) si la tesela al lado del sprite en la dirección **direction** es igual a la **tile** que se comprueba. Si no, devuelve `false` (falso).

## Ejemplo #example

Crea un mapa de teselas con tres columnas de teselas, cada una de un color. Pon un sprite en movimiento de izquierda a derecha. Cuando el sprite se acerque a una tesela, comprueba de qué color es la tesela.

```blocks
tiles.setTilemap(tilemap`level1`)
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . 1 1 1 1 1 1 . . . . . 
    . . . 1 1 9 9 9 9 9 9 1 1 . . . 
    . . . 1 9 9 9 9 9 9 9 9 1 . . . 
    . . 1 9 9 9 9 9 9 9 9 9 9 1 . . 
    . . 1 9 9 9 9 9 9 9 9 9 9 1 . . 
    . . 1 9 9 9 9 9 9 9 9 9 9 1 . . 
    . . 1 9 9 9 9 9 9 9 9 9 9 1 . . 
    . . 1 9 9 9 9 9 9 9 9 9 9 1 . . 
    . . 1 9 9 9 9 9 9 9 9 9 9 1 . . 
    . . . 1 9 9 9 9 9 9 9 9 1 . . . 
    . . . 1 1 9 9 9 9 9 9 1 1 . . . 
    . . . . . 1 1 1 1 1 1 . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
miSprite.x = 0
game.onUpdateInterval(100, function () {
    if (miSprite.tileKindAt(TileDirection.Right, assets.tile`myTile2`)) {
        miSprite.sayText("red", 100, false)
    } else if (miSprite.tileKindAt(TileDirection.Right, assets.tile`myTile1`)) {
        miSprite.sayText("green", 100, false)
    } else if (miSprite.tileKindAt(TileDirection.Right, assets.tile`myTile3`)) {
        miSprite.sayText("yellow", 100, false)
    } else if (miSprite.right >= scene.screenWidth()) {
        miSprite.x = 0
    }
    miSprite.x += 2
})
```

## Véase también #seealso

[toca tesela](/reference/scene/is-hitting-tile)

```jres
{
    "transparency16": {
        "data": "hwQQABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true
    },
    "tile1": {
        "data": "hwQQABAAAADu7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7u7g==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true,
        "displayName": "myTile"
    },
    "tile2": {
        "data": "hwQQABAAAACIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiA==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true,
        "displayName": "myTile0"
    },
    "tile3": {
        "data": "hwQQABAAAAB3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3d3dw==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true,
        "displayName": "myTile1"
    },
    "tile4": {
        "data": "hwQQABAAAAAiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIiIg==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true,
        "displayName": "myTile2"
    },
    "tile5": {
        "data": "hwQQABAAAABVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVQ==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true,
        "displayName": "myTile3"
    },
    "level1": {
        "id": "level1",
        "mimeType": "application/mkcd-tilemap",
        "data": "MTAwYTAwMDgwMDAwMDAwMTAwMDAwMzAwMDAwMjAwMDAwMDAxMDAwMDAzMDAwMDAyMDAwMDAwMDEwMDAwMDMwMDAwMDIwMDAwMDAwMTAwMDAwMzAwMDAwMjAwMDAwMDAxMDAwMDAzMDAwMDAyMDAwMDAwMDEwMDAwMDMwMDAwMDIwMDAwMDAwMTAwMDAwMzAwMDAwMjAwMDAwMDAxMDAwMDAzMDAwMDAyMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMA==",
        "tileset": [
            "myTiles.transparency16",
            "myTiles.tile3",
            "myTiles.tile4",
            "myTiles.tile5"
        ],
        "displayName": "level1"
    },
    "*": {
        "mimeType": "image/x-mkcd-f4",
        "dataEncoding": "base64",
        "namespace": "myTiles"
    }
}
```
