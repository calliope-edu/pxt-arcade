# crear proyectil desde el lado

Crea un nuevo objeto en movimiento que empieza en el borde de la pantalla.

```sig
sprites.createProjectileFromSide(img`.`, 50, 50)
```

Un proyectil es un objeto en movimiento que se aleja del lugar donde se creó. Se mueve con las velocidades (`vx` y `vy`) que tú fijas para la dirección horizontal y la vertical.

El borde de la pantalla desde el que sale el proyectil depende de la dirección de las velocidades indicadas. Las velocidades `vx` y `vy` tienen valores positivos o negativos que determinan la dirección. Según la dirección de la velocidad, el proyectil sale desde el borde que se indica en esta tabla.

|Borde|vx|vy|
|-|-|-|
|arriba a la izquierda|positivo|positivo|
|abajo a la izquierda|positivo|negativo|
|arriba a la derecha|negativo|positivo|
|abajo a la derecha|negativo|negativo|
<br/>

El proyectil tiene muchas de las propiedades que tiene un objeto que no se mueve. Se superpone con otros objetos y puede chocar con teselas y superponerse con ellas.

Los proyectiles se destruyen cuando salen de la pantalla.

## Parámetros

* **img**: una [imagen](/types/image) para el objeto proyectil.
* **vx**: la velocidad a la que se mueve el objeto en dirección horizontal.
* **vy**: la velocidad a la que se mueve el objeto en dirección vertical.

## Devuelve

* un nuevo [objeto](/types/sprite) proyectil que se mueve con las velocidades fijadas.

## Ejemplos #example

### Crear un proyectil abajo a la izquierda #ex1

Lanza un objeto proyectil desde abajo a la izquierda de la pantalla. Haz que rebote en los bordes de la pantalla.

```blocks
let proyectil = sprites.createProjectileFromSide(img`
    . . . . 5 5 5 5 5 5 5 5 . . . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
    . 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
    5 5 5 5 5 5 . . . . 5 5 5 5 5 5 
    5 5 5 5 5 . . . . . . 5 5 5 5 5 
    5 5 5 5 . . . . . . . . 5 5 5 5 
    5 5 5 5 . . . . . . . . 5 5 5 5 
    5 5 5 5 . . . . . . . . 5 5 5 5 
    5 5 5 5 . . . . . . . . 5 5 5 5 
    5 5 5 5 5 . . . . . . 5 5 5 5 5 
    5 5 5 5 5 5 . . . . 5 5 5 5 5 5 
    . 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
    . 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . . . 5 5 5 5 5 5 5 5 . . . . 
    `, 40, -30)
proyectil.setFlag(SpriteFlag.BounceOnWall, true)
```

### Crear proyectiles para todos los lados #ex2

Crea proyectiles que salgan al azar desde todos los lados de la pantalla. Muestra la dirección de los proyectiles mostrando sus propiedades físicas.

```blocks
let proyectil: Sprite = null
game.onUpdateInterval(2000, function () {
    proyectil = sprites.createProjectileFromSide(img`
        . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
        . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . 
        `, randint(-50, 50), randint(-50, 50))
    proyectil.setFlag(SpriteFlag.ShowPhysics, true)
})
```

## Véase también #seealso

[crear](/reference/sprites/create), [crear proyectil desde objeto](/reference/sprites/create-projectile-from-sprite)
