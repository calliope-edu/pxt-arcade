# tipo de objeto

Obtén un objeto de tipo de objeto a partir de un identificador de tipo de objeto.

```sig
sprites._spriteKind(0)
```

Para distinguir distintas clases de objetos, se les asigna un _tipo_ (kind). Es un valor que ayuda a reconocerlos y a decidir qué acciones se ejecutan cuando pasan cosas en el juego. Los tipos de objeto de tu juego podrían definirse así:

```typescript-ignore
namespace SpriteKind {
    export const Player = SpriteKind.create()
    export const Enemy = SpriteKind.create()
    export const Food = SpriteKind.create()
    ...
}
```

En los bloques se usa un identificador de tipo de objeto para crear un elemento de tipo de objeto que se puede asignar a una variable o usar como parámetro:

```block
let enemyKind = SpriteKind.Enemy
```

## Parámetros

* **kind**: el identificador de tipo de objeto para el que se obtiene el objeto de tipo.

## Devuelve

* un objeto de [tipo](/reference/sprites/sprite/kind) de objeto para un identificador de tipo de objeto.

## Ejemplo #example

Crea varios objetos `Food` en posiciones al azar de la pantalla. Usa un objeto de tipo de objeto para el identificador `Food` para destruir todos los objetos `Food`.

```blocks
let miSprite: Sprite = null
let foodKind = SpriteKind.Food
for (let index = 0; index <= 4; index++) {
    miSprite = sprites.create(img`
        . . . . c c c b b b b b . . . . 
        . . c c b 4 4 4 4 4 4 b b b . . 
        . c c 4 4 4 4 4 5 4 4 4 4 b c . 
        . e 4 4 4 4 4 4 4 4 4 5 4 4 e . 
        e b 4 5 4 4 5 4 4 4 4 4 4 4 b c 
        e b 4 4 4 4 4 4 4 4 4 4 5 4 4 e 
        e b b 4 4 4 4 4 4 4 4 4 4 4 b e 
        . e b 4 4 4 4 4 5 4 4 4 4 b e . 
        8 7 e e b 4 4 4 4 4 4 b e e 6 8 
        8 7 2 e e e e e e e e e e 2 7 8 
        e 6 6 2 2 2 2 2 2 2 2 2 2 6 c e 
        e c 6 7 6 6 7 7 7 6 6 7 6 c c e 
        e b e 8 8 c c 8 8 c c c 8 e b e 
        e e b e c c e e e e e c e b e e 
        . e e b b 4 4 4 4 4 4 4 4 e e . 
        . . . c c c c c e e e e e . . . 
        `, SpriteKind.Food)
    miSprite.setPosition(randint(0, scene.screenWidth()), randint(0, scene.screenHeight()))
}
for (let value of sprites.allOfKind(foodKind)) {
    pause(1000)
    value.destroy()
}
```

## Véase también #seealso

[tipo](/reference/sprites/sprite/kind)
