# Tilemaps

Una extensión para gestionar varios mapas de teselas, con bloques adicionales para mapas de teselas.

Esta extensión contiene API avanzadas para trabajar con mapas de teselas en bloques.

## Uso

## createSpritesOnTiles

El bloque ``||tiles.createSpritesOnTiles||`` crea un objeto vacío encima de cada posición que tiene la tesela indicada. Combínalo con ``||sprites.onCreated||`` para preparar los objetos vacíos con una imagen, una posición, etc.

### Parámetros

* `tileKind` es la imagen de la tesela sobre la que se crean los objetos
* `spriteKind` es el tipo del objeto que se crea

### Ejemplo 1

Crea una cajita verde en cada tesela vacía.

```blocks

sprites.onCreated(SpriteKind.Enemy, function (sprite) {
    sprite.setImage(img`
        7 7 
        7 7 
        `)
})
tiles.setTilemap(tiles.createTilemap(hex`0400040000000000000000000000000000000000`, img`
. . . . 
. . . . 
. . . . 
. . . . 
`, [myTiles.transparency16], TileScale.Sixteen))

tiles.createSpritesOnTiles(myTiles.transparency16, SpriteKind.Enemy)

```

Fuente: [microsoft/pxt-tilemaps](https://github.com/microsoft/pxt-tilemaps/tree/v1.12.0) (v1.12.0)

```package
tilemaps
```
