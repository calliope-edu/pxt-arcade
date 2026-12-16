# pause Until

Hace que tu programa espere hasta que ocurra un evento de un botón.

```sig
controller.A.pauseUntil(ControllerButtonEvent.Pressed)
```

## Parámetros

* **event**: la acción del botón que se espera. Las acciones del botón (eventos) son:
> * ``pressed``: se ha pulsado el botón
> * ``released``: se ha soltado el botón después de pulsarlo

## Ejemplo #example

Espera a que se pulse el botón ``B`` para mover un cuadrado amarillo a la esquina superior izquierda de la pantalla.

```blocks
let square = sprites.create(img`
e e e e e e 
e e e e e e 
e e e e e e 
e e e e e e 
e e e e e e 
e e e e e e 
`)
controller.B.pauseUntil(ControllerButtonEvent.Pressed)
square.x = 3
square.y = 3
```

## Véase también #seealso

[al evento](/reference/controller/button/on-event)
