# fijar tipo

Fija el tipo del objeto.

```sig
sprites.create(null).setKind(0)
```

### Parámetros

* **value**: un [número](/types/number) que es el nuevo tipo del objeto.

### Tipos de objetos

Para distinguir distintas clases de objetos, puedes asignarles un _tipo_ (kind). Es un valor que ayuda a identificarlos y a decidir qué debe pasar cuando ocurren eventos en el juego. No hay reglas ni nombres especiales para los tipos que crees. Pero siempre asignas un tipo dentro del espacio de nombres **SpriteKind**.

```typescript
namespace SpriteKind {
    export const Star = SpriteKind.create()
    export const Comet = SpriteKind.create()
}
```

Hay algunos tipos predeterminados que ya forman parte de **SpriteKind**. Son:

* SpriteKind.Player
* SpriteKind.Enemy
* SpriteKind.Food
* SpriteKind.Projectile

Cuando creas un objeto, puedes asignarle un tipo si quieres:

```block
let miSprite = sprites.create(img`
2 4
4 2
`, SpriteKind.Player)
```

```typescript-ignore
let miSprite = sprites.create(img`
2 4
4 2
`, SpriteKind.Player)
```

Si haces un juego del espacio, por ejemplo, podrías tener tipos como estos:

```typescript
namespace SpriteKind {
    export const Ship = SpriteKind.create()
    export const Planet = SpriteKind.create()
    export const Asteroid = SpriteKind.create()
    export const moon = SpriteKind.create()
}
```

Si un objeto debe cambiar a otro tipo durante el juego, por ejemplo un ``Planet`` que se convierte en un ``Asteroid``, simplemente fijas el nuevo tipo con **setKind**.

## Ejemplo #example

Crea un objeto ``Player`` y dos objetos ``Friend``. Cada 2 segundos, convierte uno de los objetos amigos en un ``Enemy``. Cada 10 segundos, haz que los objetos enemigos vuelvan a ser amigos.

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

[crear](/reference/sprites/create), [tipo](/reference/sprites/sprite/kind)
