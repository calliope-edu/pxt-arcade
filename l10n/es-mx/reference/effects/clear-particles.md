# eliminar efectos

Detiene el efecto de partículas que se está mostrando en un objeto.

```sig
effects.clearParticles(null)
```

Los efectos de partículas se asignan a un objeto al iniciarlos. Puedes detener el efecto antes de tiempo si se indicó una duración, o terminar la visualización permanente si no se indicó ninguna duración.

## Parámetros

* **anchor**: el objeto en el que se muestra el efecto.

## Ejemplo #example

### Lanzar confeti #ex1

Inicia un efecto ``confetti`` en el objeto mancha durante 5 segundos, pero detenlo ya a los 2 segundos.

```blocks
let blobject: Sprite = null
blobject = sprites.create(img`
    . a a a a .
    . a a a a .
    a a a a a a
    a a a a a a
    . a a a a .
    . a a a a .
`, 0)
blobject.startEffect(effects.confetti, 5000)
pause(2000)
effects.clearParticles(blobject)
```

### Hoguera #ex2

Muestra un efecto ``fire`` que sale de la imagen de un objeto de leña. Cuando se pulsa el botón **A**, la hoguera se apaga, y el efecto ``blizzard`` junto con el efecto ``bubble`` simulan las brasas.

```blocks
let logs: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    effects.clearParticles(logs)
    logs.startEffect(effects.blizzard, 750)
    logs.startEffect(effects.bubbles, 2000)
})
logs = sprites.create(img`
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . e . . .
    . . e e . . . . . . . e e . . .
    . . . e e e . . . e e d e . . .
    . . . e d e e e . e d e e . . .
    . . . e e d d e e d d e . . . .
    . . . . . e e d d e e . . . . .
    . . . e e d e e d d e . . . . .
    . . e e d d e e e d d e e . . .
    . . e d d e e . e e e d e e . .
    . . e e e . . . . . e e e . . .
    . . . . . . . . . . . . . . . .
`, 0)
logs.startEffect(effects.fire)
```

### Eliminar todas las partículas al instante

El bloque "eliminar efectos" elimina las fuentes. Pero si quieres quitar al instante todas las partículas de la pantalla, tienes que llamar además a `particles.clearAll()`, que por ahora solo está disponible en la programación con texto.

```typescript
let logs: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    effects.clearParticles(logs)
    logs.startEffect(effects.blizzard, 750)
    logs.startEffect(effects.bubbles, 2000)
})

controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    effects.clearParticles(logs)
    particles.clearAll()
})
logs = sprites.create(img`
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . e . . .
    . . e e . . . . . . . e e . . .
    . . . e e e . . . e e d e . . .
    . . . e d e e e . e d e e . . .
    . . . e e d d e e d d e . . . .
    . . . . . e e d d e e . . . . .
    . . . e e d e e d d e . . . . .
    . . e e d d e e e d d e e . . .
    . . e d d e e . e e e d e e . .
    . . e e e . . . . . e e e . . .
    . . . . . . . . . . . . . . . .
`, 0)
logs.startEffect(effects.fire)
```

## Véase también #seealso

[iniciar efecto](/reference/sprites/sprite/start-effect)
