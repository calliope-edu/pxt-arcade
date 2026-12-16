# Cubo atrapapelotas

![Pelota cayendo en un cubo](https://cdn.makecode.com/blob/d02bedbdd037b43ca30c991438736a6f34d64516/static/javascript-games/bouncer-bucket.png)

Este juego deja caer pelotas en la pantalla y hace que reboten mientras se mueven de izquierda a derecha. El objetivo del juego es atrapar las pelotas en un cubo antes de que reboten lejos y salgan de la pantalla. El jugador consigue puntos por cada pelota atrapada. Las pelotas se mueven a distintas velocidades, así que atrapar una pelota más rápida da más puntos.

## Conceptos del juego

### Física de sprites

Con las propiedades de movimiento de los sprites podemos simular cómo rebotan una o varias pelotas. Además de la posición, podemos asignar velocidad y aceleración a un sprite que representa una pelota. Para que el sprite se comporte como una pelota real que cae desde arriba, empieza en la parte superior de la pantalla con velocidad `0` y recibe un valor de aceleración hacia abajo. La aceleración elegida para el juego es de `100` píxeles por segundo, por segundo. Así el sprite de la pelota va más rápido a medida que cae, simulando el efecto de la gravedad. La pelota también se mueve de izquierda a derecha a una velocidad constante que depende de su color. Las pelotas verdes van despacio, a `10` píxeles por segundo. Las rojas y las naranjas van más rápido, a `20` y `30` píxeles por segundo.

### Crear el rebote

Un intervalo de actualización del juego (la función **onUpdateInterval**) comprueba si alguna pelota ha llegado a la parte inferior de la pantalla. Si es así, su velocidad se vuelve negativa para que vuelva a subir. La física del juego sabe invertir la aceleración para que la pelota vaya más despacio al subir. De hecho, se detendrá a la altura **y** donde empezó. Pero en ese momento la física del juego cambia la dirección de la aceleración y la pelota empieza a caer de nuevo.

Es un efecto bonito, pero sabemos que en la vida real una pelota llega cada vez menos alto al rebotar porque pierde energía. Podemos simularlo añadiendo un poco más de aceleración a la pelota cada vez que rebota. Así se crea un efecto de amortiguación que hace que cada rebote llegue a un punto más bajo. En el juego, la aceleración de amortiguación que se suma a la aceleración actual es `20`.

Como en el juego pueden rebotar varias pelotas a la vez, sus sprites se guardan en un array para que el intervalo de actualización del juego pueda buscar cuáles han tocado la parte inferior de la pantalla.

### Atrapar las pelotas

Las pelotas se atrapan con un sprite de cubo. El cubo se mueve con los botones izquierda y derecha para colocarlo debajo de una pelota que cae. La posición **x** del cubo se ajusta en una función **onUpdate** sumándole el cambio de los botones, o valor _delta_, **dx**. Hay un hueco de 3 píxeles para que la pelota entre en el cubo. Por eso, el valor **x** de la pelota solo puede estar a `1` píxel a cada lado del valor **x** del cubo para atraparla y conseguir puntos.

Para que sea un poco más difícil conseguir puntos, el cubo tiene que moverse a una nueva posición cada `3` segundos. Si no, el jugador podría dejar el cubo en un sitio y esperar a que las pelotas cayeran dentro por casualidad.

Cuando las pelotas chocan con el cubo pero fallan el hueco, rebotan alejándose del lado del cubo que han tocado.

El código para atrapar con el cubo usa el evento **onOverlap** para detectar cuándo un sprite de pelota llega al sprite del cubo.

### Soltar pelotas

Cada pelota se suelta en una posición aleatoria de la esquina superior de la pantalla. El jugador no puede esperar que una pelota caiga siempre en el mismo sitio. Cuando una pelota sale rebotando de la pantalla, se destruye y se sustituye por otra pelota de un tipo elegido al azar.

### Jugar

Hay dos modos de juego: una pelota y varias pelotas. Pulsa el botón **A** para soltar una sola pelota y pulsa **B** para soltar `10` pelotas a la vez. El modo de una pelota dura `45` segundos y el de varias pelotas dura `30` segundos. El jugador intenta atrapar tantas pelotas como pueda mientras corre la cuenta regresiva.

## Programa del juego

Aquí tienes el código del juego _cubo atrapapelotas_. ¡Que te diviertas!

```blocks
namespace SpriteKind {
    export const Ball = SpriteKind.create();
}
let bouncers: Sprite[] = []
let balls: Image[] = []
let catcher: Sprite = null
let deadball: Sprite = null
let sitting = 0
let playing = false
game.splash("Bouncer Bucket", "A = 1 ball, B = 10 balls")
balls.push(img`
. . 7 7 7 7 . .
. 7 7 7 7 7 7 .
7 7 7 7 7 7 7 7
7 7 7 7 7 7 7 7
7 7 7 7 7 7 7 7
7 7 7 7 7 7 7 7
. 7 7 7 7 7 7 .
. . 7 7 7 7 . .
`)
balls.push(img`
. . 2 2 2 2 . .
. 2 2 2 2 2 2 .
2 2 2 2 2 2 2 2
2 2 2 2 2 2 2 2
2 2 2 2 2 2 2 2
2 2 2 2 2 2 2 2
. 2 2 2 2 2 2 .
. . 2 2 2 2 . .
`)
balls.push(img`
. . 4 4 4 4 . .
. 4 4 4 4 4 4 .
4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4
4 4 4 4 4 4 4 4
. 4 4 4 4 4 4 .
. . 4 4 4 4 . .
`)
catcher = sprites.create(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
1 . . . . . . . . . . . . . . 1
f e e . . . . . . . . . . e e f
1 f e e . . . . . . . . e e f 1
1 1 f e e e e e e e e e e f 1 1
. 1 e f e e e e e e e e f e 1 .
. 1 e f e e e e e e e e f e 1 .
. 1 e e f f e e e e f f e e 1 .
. 1 e e e e f f f f e e e e 1 .
. 1 1 e e e e e e e e e e 1 1 .
. . 1 e e e e e e e e e e 1 . .
. . 1 e e e e e e e e e e 1 . .
. . 1 1 e e e e e e e e 1 1 . .
. . . 1 e e e e e e e e 1 . . .
. . . 1 1 1 1 1 1 1 1 1 1 . . .
`, SpriteKind.Player)
catcher.bottom = scene.screenHeight() - 1
catcher.setStayInScreen(true)
info.setScore(0)
sprites.onOverlap(SpriteKind.Ball, SpriteKind.Player, function (sprite, otroSprite) {
    if (sprite.x > otroSprite.x - 2 && sprite.x < otroSprite.x + 2) {
        if (sitting > 300) {
            otroSprite.say("nope", 200)
            sprite.vy = sprite.vy * -2
        } else {
            let normalScore = sprite.vx
            if (normalScore < 0) {
                normalScore = normalScore * -1
            }
            otroSprite.say("" + normalScore, 200)
            info.setScore(info.score() + normalScore)
            sprite.destroy()
        }
    } else if (sprite.x <= otroSprite.x) {
        sprite.vx = sprite.vx * -2
    } else {
        sprite.vx = sprite.vx * 2
    }
})
info.onCountdownEnd(function () {
    playing = false
    game.gameOver(false)
})
sprites.onDestroyed(SpriteKind.Ball, function (sprite) {
    for (let j = 0; j <= bouncers.length - 1; j++) {
        if (bouncers[j] == sprite) {
            deadball = bouncers.removeAt(j)
        }
    }
    makeBouncer()
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (!playing) {
        playing = true
        makeBouncer()
        info.startCountdown(60)
    }
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    if (!playing) {
        playing = true
        for (let i = 0; i < 10; i++) {
            makeBouncer()
        }
        info.startCountdown(30)
    }
})
function makeBouncer() {
    let ballChoice = randint(0, 2)
    let ballsCount = bouncers.unshift(sprites.create(balls[ballChoice], SpriteKind.Ball))
    bouncers[0].setFlag(SpriteFlag.AutoDestroy, true)
    bouncers[0].x = randint(0, scene.screenWidth() / 4)
    bouncers[0].y = randint(0, scene.screenHeight() / 3)
    bouncers[0].vx = 10 + ballChoice * 10
    bouncers[0].ay = 100
}
game.onUpdate(function () {
    let moveX = controller.dx()
    if (moveX != 0) {
        sitting = 0
        catcher.x += moveX
    }
})
game.onUpdateInterval(10, function () {
    for (let bouncer of bouncers) {
        if (bouncer.bottom >= scene.screenHeight() && bouncer.vy > 0) {
            bouncer.vy = bouncer.vy * -1
            bouncer.ay = bouncer.ay + 20
        }
    }
    sitting += 1
})
```