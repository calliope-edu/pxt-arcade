# repeat Delay (propiedad)

Obtiene o fija el retardo antes de que ocurra el primer evento `ControllerButtonEvent.Repeated`
cuando se mantiene pulsado un botón.

## Obtener

Obtiene el retardo actual del botón ``||controller:A||``.

```typescript-ignore
controller.A.repeatDelay
```

### Devuelve

* Un [número](/types/number) que es el retardo actual antes de que ocurra el primer
evento `ControllerButtonEvent.Repeated` cuando se mantiene pulsado el botón ``||controller:A||``

## Fijar

```typescript-ignore
controller.A.repeatDelay = 0
```

### Parámetros

* **value**: el nuevo retardo antes de que ocurra el primer evento `ControllerButtonEvent.Repeated`
cuando se mantiene pulsado el botón ``||controller:A||``

## Ejemplos #example

Mueve una figura de palitos a la izquierda y a la derecha mientras se mantengan pulsados los botones ``||controller:izquierda||`` y ``||controller:derecha||``,
sin retardo adicional antes del primer movimiento.

```typescript
let miSprite = sprites.create(img`
    . 6 6 6 6 6 .
    6 6 . . . 6 6
    6 . . . . . 6
    6 . . . . . 6
    6 6 . . . 6 6
    . 6 6 6 6 6 .
    . . . 6 . . .
    . . . 6 . . .
    . 6 6 6 6 6 .
    . . . 6 . . .
    . . . 6 . . .
    . . 6 . 6 . .
    . 6 . . . 6 .
`);

controller.left.repeatDelay = 0;
controller.right.repeatDelay = 0;

controller.left.onEvent(ControllerButtonEvent.Repeated, function () {
    miSprite.x--;
});

controller.right.onEvent(ControllerButtonEvent.Repeated, function () {
    miSprite.x++;
});
```

## Véase también #seealso

[repeatInterval](/reference/controller/button/repeat-interval),
[onEvent](/reference/controller/button/on-event)