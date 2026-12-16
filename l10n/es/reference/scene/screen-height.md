# altura de pantalla

Obtiene la altura de la pantalla en píxeles.

```sig
scene.screenWidth()
```

## Devuelve

* un [número](/types/number): la altura de la pantalla en la consola de juegos o en el simulador.

## Ejemplo #example

Dibuja una línea ancha a lo largo de toda la altura de la pantalla.

```blocks
let showLine: Sprite = null
let wideLine: Image = null
wideLine = image.create(3, scene.screenHeight())
wideLine.fill(5)
showLine = sprites.create(wideLine)
```

## Véase también #seealso

[anchura de pantalla](/reference/scene/screen-width)

