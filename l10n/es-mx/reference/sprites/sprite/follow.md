# seguir

Haz que un objeto se mueva siempre hacia la posición de otro objeto objetivo.

```sig
sprites.create(null).follow(null, 0)
```

Cuando haces que un objeto siga a un objeto objetivo, se mueve hacia el objetivo "persiguiéndolo" a una velocidad determinada. Si el objeto puede alcanzar el objetivo antes de que este vuelva a moverse, el objeto se detiene y ocupa la misma posición que el objeto objetivo. Si no se mueven, los objetos se superponen por sus centros.

## Parámetros

* **target**: el [objeto](/types/sprite) objetivo al que hay que seguir.
* **speed**: la velocidad máxima de persecución, después de acelerar, en píxeles por segundo, cuando el objeto se mueve hacia el objeto objetivo.
* **turnRate**: (opcional) el tiempo que se necesita para girar en dirección al objeto objetivo. Por ejemplo, con el valor predeterminado `400`, el objeto alcanza la velocidad **speed** en 125 milisegundos cuando gira 180 grados para perseguir al objetivo.

## Ejemplo

Crea 2 objetos. Haz que el segundo objeto siga al primero. Cada segundo, cambia al azar la posición del primer objeto en la pantalla, para que el segundo objeto lo siga persiguiendo.

```blocks
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . 7 7 7 7 7 7 . . . . . 
    . . . 7 7 7 7 7 7 7 7 7 7 . . . 
    . . . 7 7 7 7 7 7 7 7 7 7 . . . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . . 
    . . . 7 7 7 7 7 7 7 7 7 7 . . . 
    . . . 7 7 7 7 7 7 7 7 7 7 . . . 
    . . . . . 7 7 7 7 7 7 . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
let miSprite2 = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . 5 5 5 5 5 5 . . . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . . . 5 5 5 5 5 5 . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
miSprite2.follow(miSprite, 50,)
game.onUpdateInterval(1000, function () {
    miSprite.setPosition(randint(0, scene.screenWidth()), randint(0, scene.screenHeight()))
})
```

## Véase también

[dejar de seguir](/reference/sprites/sprite/unfollow),
[se superpone con](/reference/sprites/sprite/overlaps-with)
