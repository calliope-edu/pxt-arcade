# type (propiedad)

Obtén o fija el tipo (kind) de un objeto.

## Obtener

Obtén el tipo del objeto.

```block
let miSprite: Sprite = null

let myKind = miSprite.type
```

```typescript-ignore
let myKind = miSprite.type
```

### Devuelve

* un [número](/types/number) que es el tipo actual del objeto.

## Fijar

```block
let miSprite: Sprite = null

miSprite.type = 0
```

```typescript-ignore
miSprite.type = 0
```

### Parámetros

* **value**: el nuevo tipo que se fija para el objeto.

## Tipos de objetos

Para no perder la pista de las distintas clases de objetos, puedes asignarles un _tipo_ (kind). Es un valor que ayuda a reconocerlos y a decidir qué acciones se hacen cuando ocurren eventos en el juego. No hay reglas ni nombres especiales para los tipos que crees. Pero una buena idea es crear una enumeración de tipos como esta:

```typescript
enum SpriteKind {
    Player,
    Enemy
}
```

Así, cuando creas un objeto, puedes asignarle un tipo si quieres:

```block
enum SpriteKind {
    Player,
    Enemy
}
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

Si haces un juego del espacio, podrías tener tipos como estos:

```typescript
enum SpriteKind {
    Ship,
    Planet,
    Asteroid,
    Moon
}
```

## Ejemplo #example

Crea un objeto ``Player`` y dos objetos ``Friend``. Cada 2 segundos, convierte uno de los objetos amigos en un ``Enemy``. Cada 10 segundos, haz que los objetos enemigos vuelvan a ser amigos.

```blocks
enum SpriteKind {
    Player,
    Friend,
    Enemy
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
    friend1.type = SpriteKind.Friend
    friend2.type = SpriteKind.Friend
})
game.onUpdateInterval(2000, function () {
    if (friend1.type == SpriteKind.Friend) {
        friend1.type = SpriteKind.Enemy
    } else if (friend2.type == SpriteKind.Friend) {
        friend2.type = SpriteKind.Enemy
    }
})
```

## Véase también #seealso

[crear](/reference/sprites/sprite/create)
