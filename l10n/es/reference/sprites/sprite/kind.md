# tipo

Obtén el tipo del objeto.

```sig
sprites.create(null).kind()
```

Para no perder de vista las distintas clases de objetos, puedes asignarles un _tipo_. Es un valor que ayuda a reconocerlos y a decidir qué debe pasar cuando ocurren cosas en el juego. No hay reglas ni nombres especiales para los tipos que definas. Los tipos de objeto de tu juego podrían definirse así:

```typescript-ignore
namespace SpriteKind {
    export const Player = SpriteKind.create()
    export const Enemy = SpriteKind.create()
}
```

## Devuelve

* un valor [numérico](/types/number) que indica el tipo actual del objeto.

## Ejemplo #example

Crea un objeto ``Player`` y dos objetos ``Friend``. Cada 2 segundos, convierte uno de los objetos amigos en ``Enemy``. Haz que los objetos enemigos vuelvan a ser amigos cada 10 segundos.

```blocks
namespace SpriteKind {
    export const Friend = SpriteKind.create()
}
let player: Sprite = null
let friend2: Sprite = null
let friend1: Sprite = null
let greenBlock: Image = null
greenBlock = image.create(16, 16)
greenBlock.fill(7)
player = sprites.create(greenBlock, SpriteKind.Player)
friend1 = sprites.create(greenBlock, SpriteKind.Friend)
friend1.x = scene.screenWidth() / 4
friend2 = sprites.create(greenBlock, SpriteKind.Friend)
friend2.x = scene.screenWidth() * 3 / 4
game.onUpdateInterval(10000, function () {
    friend1.setKind(SpriteKind.Friend)
    friend2.setKind(SpriteKind.Friend)
})
game.onUpdateInterval(2000, function () {
    if (friend1.kind() == SpriteKind.Friend) {
        friend1.setKind(SpriteKind.Enemy)
    } else if (friend2.kind() == SpriteKind.Friend) {
        friend2.setKind(SpriteKind.Enemy)
    }
})
```

## Véase también #seealso

[fijar tipo](/reference/sprites/sprite/set-kind)
