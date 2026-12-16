# clonar

Copia una imagen para obtener otra exactamente igual.

```sig
image.create(0, 0).clone()
```

Se crea una imagen nueva como copia del original. La estructura y los colores de los píxeles son iguales.

## Devuelve

* una [imagen](/types/image) que es una copia exacta de la imagen original.

## Ejemplo #example

Crea una imagen de un monigote. Clona la imagen y muéstrala debajo de la imagen original.

```blocks
let stickPerson1 = img`
. . . a a . . .
. . a . . a . .
. . . a a . . .
. . . a . . . .
a a a a a a a .
. . . a . . . .
. . . a . . . .
. . . a . . . .
. . . a . . . .
. . a   a . . .
. a . . . a . .
. a a . . a a .
`
let stickPerson2 = stickPerson1.clone()

let showPerson1 = sprites.create(stickPerson1)
let showPerson2 = sprites.create(stickPerson2)
showPerson2.y = showPerson1.y + 16
```

## Véase también #seealso

[crear](/reference/images/create)

