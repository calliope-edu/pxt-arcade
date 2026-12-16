# y (propiedad)

Obtén o fija la posición central vertical de un objeto en la pantalla.

## Obtener

Obtén la posición central vertical del objeto.

```block
let miSprite: Sprite = null

let vert = miSprite.y
```

```typescript-ignore
let vert = miSprite.y
```

### Devuelve

* un [número](/types/number) que es la posición central vertical actual del objeto en la pantalla.

## Fijar

```block
let miSprite: Sprite = null

miSprite.y = 0
```

```typescript-ignore
miSprite.y = 0
```

### Parámetros

* **value**: la nueva posición central vertical del objeto en la pantalla.

## Posiciones de los objetos

La imagen del objeto forma un rectángulo con un número determinado de filas de píxeles. La posición **y** del objeto es la posición vertical en la pantalla de la fila de píxeles central del objeto. La posición **y** del objeto puede tener un valor mayor que la altura de la pantalla. También puede tener un valor menor que el borde superior de la pantalla (el borde superior de la pantalla es `0`, y en ese caso la posición **y** del objeto es negativa). Cuando pasa eso, el objeto no se ve en la pantalla, o solo se ve una parte.

## Ejemplo #example

Pon las posiciones **x** e **y** del objeto en `64`. Haz que el objeto diga qué valor **y** tiene.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let miSprite = sprites.create(img`
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
7 7 2 2 2 2 2 2 2 2 2 2 2 2 7 7 
7 5 7 2 2 2 2 2 2 2 2 2 2 7 4 7 
7 5 5 7 2 2 2 2 2 2 2 2 7 4 4 7 
7 5 5 5 7 2 2 2 2 2 2 7 4 4 4 7 
7 5 5 5 5 7 2 2 2 2 7 4 4 4 4 7 
7 5 5 5 5 5 7 2 2 7 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 7 8 8 7 4 4 4 4 4 7 
7 5 5 5 5 7 8 8 8 8 7 4 4 4 4 7 
7 5 5 5 7 8 8 8 8 8 8 7 4 4 4 7 
7 5 5 7 8 8 8 8 8 8 8 8 7 4 4 7 
7 5 7 8 8 8 8 8 8 8 8 8 8 7 4 7 
7 7 8 8 8 8 8 8 8 8 8 8 8 8 7 7 
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
`, SpriteKind.Example)
miSprite.x = 64
miSprite.y = 64
miSprite.say("I'm centered at y:" + miSprite.y)
```

## Véase también #seealso

[x](/reference/sprites/sprite/x),
[left](/reference/sprites/sprite/left),
[right](/reference/sprites/sprite/right),
[top](/reference/sprites/sprite/top),
[bottom](/reference/sprites/sprite/bottom)
