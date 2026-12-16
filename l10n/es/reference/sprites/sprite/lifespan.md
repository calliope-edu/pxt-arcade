# lifespan (propiedad)

Obtén o fija la vida útil de un objeto en milisegundos.

## Obtener

Obtén la vida útil del objeto.

```block
let miSprite: Sprite = null

let lifetime = miSprite.lifespan
```

```typescript-ignore
let lifetime = miSprite.lifespan
```

### Devuelve

* un [número](/types/number) que indica la vida útil actual del objeto en milisegundos.

## Fijar

```block
let miSprite: Sprite = null

miSprite.lifespan = 0
```

```typescript-ignore
miSprite.lifespan = 0
```

### Parámetros

* **value**: la nueva vida útil del objeto.

## Vida útil de un objeto

Los objetos que no se destruyen automáticamente se quedan en el juego hasta que se destruyen con su función **destroy** o hasta que se acaba su vida útil. Tienes que fijar la vida útil para que un objeto viva solo un tiempo limitado. Con la vida útil consigues que un objeto salga del juego después de un tiempo determinado.

Cuando se crea un objeto, su vida útil es infinita y sigue así hasta que la fijas en un número. En cuanto la fijas, la vida útil cuenta hacia atrás hasta `0`. Puedes volver a fijar el valor de la vida útil para mantener vivo un objeto durante más tiempo, como premio para tu jugador.

## Ejemplo #example

Crea un objeto ``Player`` y fija su ``lifespan`` en `1000` milisegundos (o `1` segundo).

```blocks
let orangeBlock = image.create(16, 16)
orangeBlock.fill(4)
orangeBlock.drawRect(0, 0, 16, 16, 1)
let player = sprites.create(orangeBlock, SpriteKind.Player)
player.lifespan = 1000
```

## Véase también #seealso

[crear](/reference/sprites/create),
[al actualizar](/reference/game/on-update)
