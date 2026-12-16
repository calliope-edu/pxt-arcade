# repeat Interval (propiedad)

Obtiene o establece el intervalo entre cada aparición del evento `ControllerButtonEvent.Repeated`
mientras mantienes pulsado un botón.

## Obtener

Obtiene el intervalo de repetición actual del botón ``||controller:A||``.

```typescript-ignore
controller.A.repeatInterval
```

### Devuelve

* un [número](/types/number) que es el intervalo actual entre cada evento
`ControllerButtonEvent.Repeated` mientras se mantiene pulsado el botón ``||controller:A||``

## Establecer

```typescript-ignore
controller.A.repeatInterval = 0
```

### Parámetros

* **value**: el nuevo retardo entre los eventos `ControllerButtonEvent.Repeated`
mientras se mantiene pulsado el botón ``||controller:A||``

## Ejemplos #example

Crea un ``||sprites:proyectil||`` de pato cada segundo que mantengas pulsado
el botón ``||controller:A||``.

```typescript
controller.A.repeatInterval = 1000;
controller.A.repeatDelay = 0;

controller.A.onEvent(ControllerButtonEvent.Repeated, function () {
    let myProjectile = sprites.createProjectileFromSide(img`
        . . . . . . . . . . b 5 b . . .
        . . . . . . . . . b 5 b . . . .
        . . . . . . . . . b c . . . . .
        . . . . . . b b b b b b . . . .
        . . . . . b b 5 5 5 5 5 b . . .
        . . . . b b 5 d 1 f 5 5 d f . .
        . . . . b 5 5 1 f f 5 d 4 c . .
        . . . . b 5 5 d f b d d 4 4 . .
        b d d d b b d 5 5 5 4 4 4 4 4 b
        b b d 5 5 5 b 5 5 4 4 4 4 4 b .
        b d c 5 5 5 5 d 5 5 5 5 5 b . .
        c d d c d 5 5 b 5 5 5 5 5 5 b .
        c b d d c c b 5 5 5 5 5 5 5 b .
        . c d d d d d d 5 5 5 5 5 d b .
        . . c b d d d d d 5 5 5 b b . .
        . . . c c c c c c c c b b . . .
    `, 50, 0);
});
```

## Véase también #seealso

[repeatDelay](/reference/controller/button/repeat-delay),
[onEvent](/reference/controller/button/on-event)