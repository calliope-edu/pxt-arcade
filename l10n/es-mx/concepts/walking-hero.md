# Héroe caminante

## {Introducción @unplugged}

Los ``||sprites:Objetos||`` pueden representar a los **personajes** de tu juego. Pueden ser cualquier cosa: monedas que recoger, enemigos que esquivar o láseres que dispara una nave espacial.

En este tutorial crearás el personaje principal de un juego y harás que camine con los botones del control.

## {Paso 1 @fullscreen}

Busca ``||variables(sprites):fijar miSprite a||`` en ``||sprites:Objetos||``. Arrastra el bloque dentro de ``||loops:al inicio||``.

Este ``||sprites:objeto||`` es el personaje principal del juego. Pero de momento todavía no tiene imagen y no hace nada.

```blocks
let miSprite = sprites.create(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, SpriteKind.Player)
```

## {Paso 2 @fullscreen}

Haz clic en el recuadro gris de ``||variables(sprites):fijar miSprite a||`` para abrir el editor de imágenes. Úsalo para dibujar una imagen para tu nuevo sprite.

Cuando cierres el editor de imágenes haciendo clic fuera de él, tu imagen aparecerá en el centro de la pantalla del simulador.

```blocks
let miSprite: Sprite = null
miSprite = sprites.create(img`
. . . . . . . . 7 7 . . . . . .
. . . . . . . 7 7 7 . . . . . .
. . . . . . 7 7 7 7 . . . . . .
. . . . . 7 7 7 7 7 . . . . . .
. . . . . . d d d d . . . . . .
. . . . . . f d f d . . . . . .
. . . . . . d d d d . . . . . .
. . . . 7 7 7 7 7 7 7 7 . . . .
. . . . 7 7 7 7 7 7 7 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . . . 6 . . 6 . . . . . .
. . . . . 6 6 . 6 6 . . . . . .
. . . . 6 6 6 6 6 6 . . . . . .
`, SpriteKind.Player)
```

## {Paso 3 @fullscreen}

Este ``||sprites:objeto||`` es el personaje principal de nuestro juego, así que queremos que se mueva cuando el jugador o la jugadora pulse los botones.

Busca ``||controller:mover miSprite con los botones||`` en ``||controller:Controles||``. Coloca el bloque debajo de ``||variables(sprites):fijar miSprite a||``.

```blocks
let miSprite: Sprite = null
miSprite = sprites.create(img`
. . . . . . . . 7 7 . . . . . .
. . . . . . . 7 7 7 . . . . . .
. . . . . . 7 7 7 7 . . . . . .
. . . . . 7 7 7 7 7 . . . . . .
. . . . . . d d d d . . . . . .
. . . . . . f d f d . . . . . .
. . . . . . d d d d . . . . . .
. . . . 7 7 7 7 7 7 7 7 . . . .
. . . . 7 7 7 7 7 7 7 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . 7 . 7 7 7 7 . 7 . . . .
. . . . . . 6 . . 6 . . . . . .
. . . . . 6 6 . 6 6 . . . . . .
. . . . 6 6 6 6 6 6 . . . . . .
`, SpriteKind.Player)
controller.moveSprite(miSprite)
```

## {¡Lo has conseguido!}

¡Genial, ahora tu héroe camina en cuanto alguien pulsa uno de los botones de dirección!
