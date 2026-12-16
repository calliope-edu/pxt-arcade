# Criba de Eratóstenes

La criba de Eratóstenes es un método iterativo para descubrir los números primos en la sucesión de los números naturales (enteros positivos que empiezan en `1`). Funciona así: tomas cada número, empezando por `2` (ya que `1` siempre es divisor de todo), y lo usas como divisor para eliminar todos los números que son múltiplos suyos. Así, para los números naturales...

```
2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15...
```

Empezando por `2`, se elimina cada **segundo** número y queda:

```
2, 3, _, 5, _, 7, _, 9, __, 11, __, 13, __, 15...
```

Después, empezando por `3`, se elimina cada **tercer** número y queda:

```
2, 3, _, 5, _, 7, _, _, __, 11, __, 13, __, __...
```

Esto continúa hasta que has eliminado todos los múltiplos de cada número y llegas al límite de los números que estás probando, como `15` en este ejemplo. Los números que quedan son los números primos de la sucesión que has recorrido.

Una vez terminada la primera pasada con `2`, no hace falta probar ningún divisor que sea un número ``even`` (par), porque ya están eliminados.

## Juego de la criba

```typescript
enum SieveSteps {
    StartList,
    PrintList,
    EndList,
    Scan,
    StartCollect,
    DoCollect,
    EndCollect,
    DropBounce,
    Idle
}

let spriteList: Sprite[] = null
let boxSprite: Sprite = null
let boxX = 0
let boxY = 0
let j = 0
let factor = 2
let idleCount = 0
let idleReturn = SieveSteps.Idle
let step = SieveSteps.StartList
let naturals = 0
game.splash("Sieve of Eratosthenes")

game.onUpdateInterval(10, function () {
    switch (step) {
        case SieveSteps.StartList:
            boxY = 5
            boxX = 4
            naturals = 2
            step = SieveSteps.PrintList
            break

        case SieveSteps.PrintList:
            if (boxY + 14 < scene.screenHeight()) {
                if (boxX + 16 >= scene.screenWidth()) {
                    boxX = 4
                    boxY += 14
                } else {
                    boxSprite = sprites.create(img`
                        b b b b b b b b b b b b b b b b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b 4 4 4 4 4 4 4 4 4 4 4 4 4 4 b
                        b b b b b b b b b b b b b b b b
                    `, SpriteKind.Player)
                    boxSprite.setBounceOnWall(true)
                    boxSprite.image.printCenter("" + naturals, 2)
                    boxSprite.left = boxX
                    boxSprite.top = boxY
                    boxX += 17
                    naturals += 1
                    music.playTone(Note.C, BeatFraction.Sixteenth)
                    idleCount = 5
                    idleReturn = SieveSteps.PrintList
                    step = SieveSteps.Idle
                }
            } else {
                step = SieveSteps.EndList
            }
            break

        case SieveSteps.EndList:
            spriteList = sprites.allOfKind(SpriteKind.Player)
            game.showLongText("Scan for primes in the sequence of numbers. The score will show your current factor.", DialogLayout.Center)
            step = SieveSteps.Scan
            break

        case SieveSteps.Scan:
            j += factor
            if (j < spriteList.length) {
                if (spriteList[j].image.getPixel(0, 0) > 0) {
                    spriteList[j].startEffect(effects.disintegrate, 200)
                    spriteList[j].image.fill(0)
                    music.playTone(Note.C5, BeatFraction.Sixteenth)
                    idleCount = 10
                    idleReturn = SieveSteps.Scan
                    step = SieveSteps.Idle
                }
            } else {
                if (factor > 2) {
                    factor += 2
                } else {
                    factor += 1
                }
                j = factor - 2
            }
            if (factor > spriteList.length + 2) {
                step = SieveSteps.StartCollect
            } else {
                info.setScore(factor)
            }
            break

        case SieveSteps.StartCollect:
            boxY = 5
            boxX = 4
            j = 0
            step = SieveSteps.DoCollect
            break

        case SieveSteps.DoCollect:
            if (j < spriteList.length) {
                if (spriteList[j].image.getPixel(0, 0) > 0) {
                    if (boxX + 16 >= scene.screenWidth()) {
                        boxX = 4
                        boxY += 14
                    }
                    spriteList[j].left = boxX
                    spriteList[j].top = boxY
                    boxX += 17
                    music.playTone(Note.FSharp4, BeatFraction.Sixteenth)
                    idleCount = 10
                    idleReturn = SieveSteps.DoCollect
                    step = SieveSteps.Idle
                }
                j += 1
            } else {
                idleCount = 2
                idleReturn = SieveSteps.EndCollect
                step = SieveSteps.Idle
            }
            break

        case SieveSteps.EndCollect:
            step = SieveSteps.Idle
            music.jumpDown.play()
            idleCount = 100
            idleReturn = SieveSteps.DropBounce
            step = SieveSteps.Idle
            break

        case SieveSteps.DropBounce:
            music.magicWand.play()
            for (let box of spriteList) {
                box.ay = randint(100, 400)
            }
            idleCount = -1
            step = SieveSteps.Idle
            break

        case SieveSteps.Idle:
            if (idleCount > 0) {
                idleCount += -1
            } else if (idleCount == 0) {
                step = idleReturn
            }
            break
    }
})
```
