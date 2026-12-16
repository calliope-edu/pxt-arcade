# Pi con Monte Carlo

Calcula un valor aproximado de **Pi** comparando el área de un círculo y la de un cuadrado.

## La idea es esta...

Vale, imaginemos que un círculo cabe dentro de un cuadrado de forma que el borde del círculo toca los lados del cuadrado. Si decimos que el radio del círculo, llamado `r`, es `1`, entonces cada lado del cuadrado mide `2`, o sea `2 * r`. El área del círculo es `pi * (r ** 2)` y el área del cuadrado es `(r * 2) ** 2`. Como no sabemos cuánto vale `pi`, podemos establecer una relación entre el área del círculo y el área del cuadrado para calcular el valor de `pi`.

### Círculo y cuadrado

Una relación interesante entre el círculo y el cuadrado es que el área del círculo dividida entre el área del cuadrado es:

`proporción de áreas = (pi * (r * * 2))/(r * 2) * * 2) = pi/4`

Bueno, vemos que si conociéramos el área del círculo y la del cuadrado, ¡podríamos averiguar cuánto vale `pi`! Es así de sencillo:

`pi = (área del círculo) / (área del cuadrado) * 4`

así que...

    proporción de áreas = (área del círculo) / (área del cuadrado)
    pi = (proporción de áreas) * 4
    

Pero hay un problema. Conocemos el área del cuadrado, que es `4`, pero ¿cuál es el área del círculo?

¡Ese es el dilema! Necesitamos saber el área del círculo para averiguar cuánto vale `pi`, ¡y necesitamos el valor de `pi` para calcular el área del círculo!

### Puntos, muchos puntos

¿Y si tuviéramos un montón de puntos muy pequeñitos con los que rellenar tanto el círculo como el cuadrado? Intentaremos cubrir el área de las dos formas con tantos puntos como sea posible.

Si contamos los puntos colocados en el círculo y en el cuadrado, podríamos encontrar la `proporción de áreas` entre las dos formas. Y con la ecuación de arriba podemos descubrir `pi` si tenemos esa proporción. La `proporción de áreas` es:

`proporción de áreas = (puntos en el círculo) / ((puntos en el círculo) + (puntos solo en el cuadrado))`

Claro que con puntos infinitamente pequeños no podemos rellenar del todo el área de las dos formas, pero sí podemos meter suficientes para obtener una proporción útil entre el círculo y el cuadrado.

### Crear y contar puntos

Para crear los «puntos» podemos generar al azar un valor de coordenada y comprobar si cabe como punto dentro de la forma que queremos rellenar. Si cabe, aumenta el número de puntos e intenta crear más durante un rato. Cuantos más puntos se creen, más precisa será nuestra `proporción de áreas`.

### Simulación de Monte Carlo

Este método de rellenar con puntos de coordenadas, contarlos y usar la diferencia o la proporción entre los recuentos se llama simulación, o aproximación, de *Monte Carlo*.

## Aproximación de Pi con Monte Carlo

Para que nuestra aproximación de Pi parezca más un juego, la haremos visual dibujando un círculo dentro de un cuadrado y rellenando después las formas con puntos.

Se dibuja, o *inscribe*, una imagen de un círculo dentro de una imagen de un cuadrado usando la ecuación del círculo. Se crean dos sprites para las formas y se inicia la simulación de Monte Carlo. Poco después de empezar, los sprites se separan deslizándose para que puedas ver cómo se llena de puntos cada forma.

Se hace una prueba con `1000000` puntos para cada forma. El radio de la simulación para el círculo es `5000`. Como es mucho más grande de lo que cabe en la pantalla, tenemos que usarlo como radio virtual para las formas reales de la pantalla. La forma de la pantalla usa un tamaño escalado para el radio del círculo.

La cantidad de puntos que caben en el círculo se muestra como puntuación del juego. En cualquier momento antes de que termine la simulación, puedes pulsar el botón **B** para ver el valor aproximado actual de Pi.

El evento [onLifeZero](/reference/info/on-life-zero) te avisa de que la simulación ha terminado. Se muestra la última puntuación de puntos y el valor aproximado final aparece en un cuadro de texto.

```blocks
namespace SpriteKind {
    export const Square = SpriteKind.create();
    export const Circle = SpriteKind.create();
}
let sqImage: Image = null
let cirImage: Image = null
let mCircle: Sprite = null
let mSquare: Sprite = null

let circleDots = 0
let squareDots = 0
let yy = 0
let xx = 0
let j = 0
let delay = 0
let simulate = false

// set the radius and side length for the shapes
const r = scene.screenHeight() / 4
const l = r * 2 + 1

// total dots (sample count)
const dots = 1000000
// virtual radius length
const r2 = 5000

// scale the actual radius from the virtual radius
const scale = (r + 1) / r2

sqImage = image.create(l, l)
sqImage.fill(0)
sqImage.drawRect(0, 0, l, l, 1)
cirImage = image.create(l, l)
cirImage.fill(0)

game.splash("Approximate Pi", "Monte Carlo Method")

mSquare = sprites.create(sqImage, SpriteKind.Square)
mSquare.setFlag(SpriteFlag.AutoDestroy, true)
drawCircle()
mCircle = sprites.create(cirImage, SpriteKind.Circle)

info.onLifeZero(function () {
    info.setScore(circleDots)
    game.showLongText("Pi: " + 4 * circleDots / squareDots, DialogLayout.Bottom)
    mCircle.say("Bye..")
    mCircle.vx = 1000
    mSquare.say("..we have Pi")
    mSquare.ax = 50
})

sprites.onDestroyed(SpriteKind.Square, function (sprite: Sprite) {
    game.reset()
})

controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Pi: " + 4 * circleDots / squareDots + " using " + circleDots + " dots", DialogLayout.Bottom)
})

function drawCircle() {
    // draw a circle outline using random dots!
    for (let i = 0; i < dots; i++) {
        xx = randint(0, 2 * r) - r
        yy = randint(0, 2 * r) - r
        // test if the point will draw the circle
        if ((xx * xx + yy * yy >= r ** 2) && (xx * xx + yy * yy < (r + 1) ** 2)) {
            cirImage.setPixel(xx + r, yy + r, 1)
        }
    }
}

game.onUpdateInterval(100, function () {
    if (delay > 10) { // start simulation
        simulate = true
    }
    if (delay > 20) { // slide shape apart
        if (mCircle.x < scene.screenWidth() - 3 * r / 2) {
            mSquare.x += -1
            mCircle.x += 1
        }
    }
    delay += 1
})

forever(function () {
    // A simple Monte Carlo simulation to approximate Pi
    //
    while (j < dots && simulate) {
        // generate a point within the square
        xx = randint(0, 2 * r2) - r2
        yy = randint(0, 2 * r2) - r2
        sqImage.setPixel(xx * scale + r, yy * scale + r, 7)
        squareDots += 1

        // test if the point is within the circle
        // sqrt(x**2 + y**2) < r ==> x**2 + y**2 < r**2
        if (xx * xx + yy * yy <= r2 ** 2) {
            circleDots += 1
            // scale to screen coordinates
            xx = xx * scale;
            yy = yy * scale;
            // shift over the x or y == 0 position
            if (xx < 0) xx += 1
            if (yy < 0) yy += 1
            cirImage.setPixel(xx + r, yy + r, 2)
        }
        // after a little while just quickly finish the simulation
        if (squareDots < dots / 50 && squareDots % 100 == 0) {
            info.setScore(circleDots)
            pause(100)
        }
        j += 1
        if (j >= dots) {
            info.setScore(circleDots)
            info.setLife(0)
        }
    }
})
```