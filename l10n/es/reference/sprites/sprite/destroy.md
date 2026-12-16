# destruir

Destruye el objeto.

```sig
sprites.create(null).destroy()
```

El objeto se destruye a sí mismo enseguida. El objeto se quita del juego y ya no se superpone ni choca con otros objetos.

Los objetos también se destruyen cuando su [vida útil](/reference/sprites/sprite/lifespan) llega a `0`, o cuando tienen activado el indicador ``auto destroy`` y salen de la pantalla.

También puedes elegir un efecto de partículas opcional que se muestra en el objeto al destruirlo.

## Parámetros

* **effect**: un efecto integrado opcional que se muestra cuando se destruye el objeto.


## Ejemplo #example

### Tragarse al jugador #ex1

Crea un objeto ``Player`` y un objeto ``Enemy``. El jugador se mueve hacia la zona abierta del objeto enemigo. Cuando se detecta que los dos se superponen, destruye el ``Player``.

```blocks
let enemy: Sprite = null
let catchBox: Image = null
let player: Sprite = null
let yellowBlock: Image = null

yellowBlock = image.create(16, 16)
yellowBlock.fill(5)
yellowBlock.drawRect(0, 0, 16, 16, 1)
player = sprites.create(yellowBlock, SpriteKind.Player)
player.left = 0
catchBox = image.create(32, 32)
catchBox.drawRect(0, 0, 32, 32, 1)
catchBox.drawLine(0, 6, 0, 25, 0)
enemy = sprites.create(catchBox, SpriteKind.Enemy)
enemy.right = scene.screenWidth() - 16
player.vx = 20
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite, otroSprite) {
    otroSprite.say("Gulp!", 1000)
    sprite.destroy()
})
```

### Mostrar un efecto de destrucción #ex2

Crea un objeto cuadrado. Destruye el objeto después de 3 segundos y muestra un efecto ``fountain``.

```blocks
let square = image.create(32, 32)
square.fill(2)
square.drawRect(0, 0, 32, 32, 1)
let sqSprite = sprites.create(square)
pause(3000)
sqSprite.destroy(effects.fountain)
```

## Véase también #seealso

[al destruir](/reference/sprites/on-destroyed),
[vida útil](/reference/sprites/sprite/lifespan),
[fijar indicador](/reference/sprites/sprite/set-flag)
