# Objetos

Crea y mueve objetos del juego. Reacciona a las superposiciones entre objetos.

## Crear sprites

```cards
sprites.create(img`.`, SpriteKind.Player)
sprites.createProjectileFromSprite(img`.`, null, 50, 50)
sprites.createProjectileFromSide(img`.`, 50, 50)
```

## Acciones de sprites

```cards
sprites.create(null).say("")
sprites.create(null).overlapsWith(null)
sprites.create(null).destroy()
sprites.create(null).setFlag(0, false)
sprites.create(null).setImage(null)
sprites.create(null).setPosition(0, 0)
sprites.create(null).setKind(0)
sprites.create(null).kind()
sprites.create(null).setBounceOnWall(false)
sprites.create(null).setStayInScreen(false)
sprites.create(null).setScale(1, ScaleAnchor.Middle)
sprites.create(null).changeScale(1, ScaleAnchor.Middle)
```

## Efectos de sprites

```cards
sprites.create(null).startEffect(effects.spray, 500)
effects.clearParticles(null)
```

## Eventos de sprites

```cards
sprites.onCreated(0, function (sprite) {})
sprites.onDestroyed(0, function (sprite) {})
sprites.onOverlap(0, 0, function (sprite, otroSprite) {})
```

## Propiedades de sprites

### Posición

* [**x - posición horizontal**](/reference/sprites/sprite/x)
* [**y - posición vertical**](/reference/sprites/sprite/y)
* [**z - profundidad**](/reference/sprites/sprite/z)
* [**izquierda**](/reference/sprites/sprite/left)
* [**derecha**](/reference/sprites/sprite/right)
* [**arriba**](/reference/sprites/sprite/top)
* [**abajo**](/reference/sprites/sprite/bottom)

### Física

* [**vx - velocidad x**](/reference/sprites/sprite/vx)
* [**vy - velocidad y**](/reference/sprites/sprite/vy)
* [**ax - aceleración x**](/reference/sprites/sprite/ax)
* [**ay - aceleración y**](/reference/sprites/sprite/ay)
* [**fx - fricción x**](/reference/sprites/sprite/fx)
* [**fy - fricción y**](/reference/sprites/sprite/fy)

### Imagen y atributos

* [**imagen**](/reference/sprites/sprite/image)
* [**anchura**](/reference/sprites/sprite/width)
* [**altura**](/reference/sprites/sprite/height)
* [**tiempo de vida**](/reference/sprites/sprite/lifespan)

### Escalado

* [**sx - escala x**](/reference/sprites/sprite/sx)
* [**sy - escala y**](/reference/sprites/sprite/sy)
* [**escala**](/reference/sprites/sprite/scale)

## Véase también

[crear](/reference/sprites/create),
[crear proyectil desde el lado](/reference/sprites/create-projectile-from-side),
[crear proyectil desde sprite](/reference/sprites/create-projectile-from-sprite),
[decir](/reference/sprites/sprite/say),
[se superpone con](/reference/sprites/sprite/overlaps-with),
[destruir](/reference/sprites/sprite/destroy),
[fijar indicador](/reference/sprites/sprite/set-flag),
[fijar permanecer en pantalla](/reference/sprites/sprite/set-stay-in-screen),
[fijar rebotar en la pared](/reference/sprites/sprite/set-bounce-on-wall),
[fijar imagen](/reference/sprites/sprite/set-image),
[fijar posición](/reference/sprites/sprite/set-position),
[fijar tipo](/reference/sprites/sprite/set-kind),
[tipo](/reference/sprites/sprite/kind),
[iniciar efecto](/reference/sprites/sprite/start-effect),
[borrar partículas](/reference/effects/clear-particles),
[al crear](/reference/sprites/on-created),
[al destruir](/reference/sprites/on-destroyed),
[cuando se superpone](/reference/sprites/on-overlap),
[fijar escala](/reference/sprites/sprite/set-scale),
[cambiar escala](/reference/sprites/sprite/change-scale)
