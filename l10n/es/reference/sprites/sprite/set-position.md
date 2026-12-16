# fijar posición

Fija la posición central de un objeto en la pantalla.

```sig
sprites.create(null).setPosition(0, 0)
```

### Parámetros

* **x**: la nueva posición central horizontal del objeto en la pantalla.
* **y**: la nueva posición central vertical del objeto en la pantalla.

## Posiciones de los objetos

La imagen del objeto forma un rectángulo con un número determinado de filas y columnas de píxeles. La posición **x** del objeto es la posición horizontal en la pantalla de la columna de píxeles central del objeto. La posición **y** del objeto es la posición vertical de la fila de píxeles central del objeto.

La posición **x** del objeto puede tener un valor mayor que el ancho de la pantalla. También puede tener un valor que quede a la izquierda de la pantalla (el borde izquierdo de la pantalla es `0`, y en ese caso la posición **x** del objeto es negativa). Cuando pasa eso, el objeto no se ve en la pantalla, o solo se ve una parte.

Del mismo modo, la posición **y** del objeto puede tener un valor mayor que la altura de la pantalla. También puede tener un valor que quede por encima de la pantalla (el borde superior de la pantalla es `0`, y en ese caso la posición **y** del objeto es negativa).

## Ejemplo #example

Pon la posición **x** y la posición **y** del objeto en `64`. Haz que el objeto diga qué valores **x** e **y** tiene.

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
miSprite.setPosition(64, 64)
miSprite.say("I'm centered at x:" + miSprite.x + ", y:" + miSprite.y)
```

## Véase también #seealso

[x](/reference/sprites/sprite/x),
[y](/reference/sprites/sprite/y),
[left](/reference/sprites/sprite/left),
[right](/reference/sprites/sprite/right),
[top](/reference/sprites/sprite/top),
[bottom](/reference/sprites/sprite/bottom)

