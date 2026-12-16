# anchura de pantalla

Averigua la anchura de la pantalla en píxeles.

```sig
scene.screenWidth()
```

## Devuelve

* un [número](/types/number) que indica la anchura de la pantalla en la consola de juegos o en el simulador.

## Ejemplo #example

Dibuja una línea ancha a lo largo de toda la pantalla.

```blocks
let showLine: Sprite = null
let wideLine: Image = null
wideLine = image.create(scene.screenWidth(), 3)
wideLine.fill(5)
showLine = sprites.create(wideLine)
```

## Véase también #seealso

[altura de pantalla](/reference/scene/screen-height)

