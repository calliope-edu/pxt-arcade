# Teselas y espiral de Fibonacci

![Teselado y espiral de Fibonacci](https://cdn.makecode.com/blob/0d86bf44144b8e4a72a012d203d1afa11aafd816/static/graphics-math/fibo-tile-spiral/fibo-tile-spiral.gif)

Los números de Fibonacci forman una serie de números, o _sucesión_, en la que cada número es la suma de los dos anteriores. La sucesión empieza con `0` y el siguiente número es `1`. El tercer número también es `1`, porque `0 + 1 = 1`. Los números que siguen son `1 + 1 = 2`, `1 + 2 = 3`, y así sucesivamente. Los 10 primeros números de la sucesión son:

``0, 1, 1, 2, 3, 5, 8, 13, 21, 34``

Como cada número de la sucesión es la suma de los dos anteriores, los números de Fibonacci se usan a veces para representar ritmos de crecimiento de la naturaleza.

![Teselado de Fibonacci con una espiral dentro](https://cdn.makecode.com/blob/b92e45c4d6434668082f6a1eb5e2027416de448d/static/graphics-math/fibo-tile-spiral/fibo-tile-spiral.jpg)

En la imagen de arriba se dibujan cuadrados cuyos lados miden lo mismo que un número de Fibonacci. Verás que los cuadrados encajan perfectamente formando una espiral que empieza en el cuadrado más pequeño y se va abriendo en sentido contrario a las agujas del reloj. Además, dentro de los cuadrados se dibuja una espiral de verdad con arcos de un cuarto de círculo cuyo radio es el número de Fibonacci de ese cuadrado. A medida que se dibujan más cuadrados y arcos, la superficie de dibujo se va llenando de forma «natural». Cada cuadrado más grande encaja junto a los más pequeños sin dejar huecos y la espiral crece suavemente con una curva natural.

## Generar números de Fibonacci

Una forma sencilla de mostrar los números de Fibonacci es generarlos en un bucle y mostrar cada número como puntuación del juego. Así puedes mostrar los `10` primeros números:

```blocks
let f0 = 0
let f1 = 1
let fibo = 0
for (let i = 0; i < 10; i++) {
    info.setScore(fibo)
    f0 = f1
    f1 = fibo
    fibo = f1 + f0
    pause(1000)
}
```

## Teselado de Fibonacci

Las teselas de Fibonacci son sprites con imágenes cuadradas. Los lados de cada imagen cuadrada miden lo mismo que el número de Fibonacci actual. Cada sprite cuadrado que se crea se coloca junto al cuadrado anterior siguiendo un patrón en sentido contrario a las agujas del reloj. Para ello usamos una secuencia de giro de 4 pasos que coloca cada nuevo cuadrado en el lugar correcto junto al anterior.

El paso de giro actual se guarda en la variable ``rotation``. Un giro completo tiene 4 pasos, así que la variable ``rotation`` vuelve a `0` después de colocar el sprite cuadrado en el paso de giro `4`.

Tenemos que recordar la posición de cada sprite anterior para colocar el siguiente sprite en el sitio adecuado. El sprite anterior se guarda en la variable ``fibSprite0``. El primer cuadrado es un cuadrado «virtual», ya que sus lados miden `0`.

La secuencia se ejecuta para `14` cuadrados y cada cuadrado usa un color distinto.

```blocks
let fibSprite: Sprite = null
let fibSquare: Image = null
let rotate = 0
let clr = 1
let repeat = 14
let f = 0
let f0 = 0
let f1 = 1

let fibSprite0 = sprites.create(img`.`, 0)
fibSprite0.top += 20
game.onUpdateInterval(1000, function () {
    if (repeat > 0) {
        f0 = f1
        f1 = f
        f = f1 + f0
        info.setScore(f)
        repeat += -1
        fibSquare = image.create(f, f)
        fibSquare.fillRect(0, 0, f, f, clr)
        clr += 1
        fibSprite = sprites.create(fibSquare, 0)
        if (rotate == 0) {
            fibSprite.top = fibSprite0.bottom
            fibSprite.left = fibSprite0.left
            rotate += 1
        } else if (rotate == 1) {
            fibSprite.bottom = fibSprite0.bottom
            fibSprite.left = fibSprite0.right
            rotate += 1
        } else if (rotate == 2) {
            fibSprite.bottom = fibSprite0.top
            fibSprite.right = fibSprite0.right
            rotate += 1
        } else if (rotate == 3) {
            fibSprite.top = fibSprite0.top
            fibSprite.right = fibSprite0.left
            rotate = 0
        }
        fibSprite0 = fibSprite
    }
})
```

## Espiral de Fibonacci

Podemos añadir una espiral de Fibonacci a los cuadrados del programa anterior usando una función que dibuje arcos. La función puede usar el valor actual del número de Fibonacci como radio del arco. Sigue la secuencia de giro para saber en qué dirección dibujar el arco. Los arcos se dibujan en las imágenes de los cuadrados con puntos aleatorios que pintan la línea del arco.

```blocks
let f = 0
let x = 0
let y = 0
let rotate = 0
let fibSquare: Image = null

function drawArc() {
    // draw a circle arc using random dots!
    for (let i = 0; i < 100000; i++) {
        x = randint(0, f)
        y = randint(0, f)
        // test if the point will draw the circle
        if (x * x + y * y >= (f - 1) ** 2 && x * x + y * y < (f + 1) ** 2) {
            if (rotate == 0) {
                x = f - x
                y = f - y
            } else if (rotate == 1) {
                x = f - x
            } else if (rotate == 3) {
                y = f - y
            }
            fibSquare.setPixel(x, y, 1)
        }
    }
}

drawArc()
```

Añade la función **drawArc** al programa anterior y llámala justo antes de actualizar el sprite de Fibonacci anterior:

```block
let fibSprite0: Sprite = null
let fibSprite: Sprite = null
function drawArc() {}
drawArc()
fibSprite0 = fibSprite
```

## Desplazar la vista

Al final, los cuadrados y la espiral se saldrán de la vista de la pantalla. Para ver todos los cuadrados puedes añadir código para desplazar la vista. El siguiente código usa los botones de flecha para cambiar el centro de la cámara y así desplazar la vista de la pantalla en 4 direcciones.

```blocks
let cx = scene.screenWidth() / 2
let cy = scene.screenHeight() / 2

controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    cx += -20
    scene.centerCameraAt(cx, cy)
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    cx += 20
    scene.centerCameraAt(cx, cy)
})
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    cy += -15
    scene.centerCameraAt(cx, cy)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    cy += 15
    scene.centerCameraAt(cx, cy)
})
```

## Programa completo

El programa completo contiene el código para dibujar las teselas, la función de arcos para dibujar la espiral y el código para desplazar la pantalla.

```blocks
let fibSprite: Sprite = null
let fibSquare: Image = null
let rotate = 0
let x = 0
let y = 0
let clr = 1
let repeat = 14
let f = 0
let f0 = 0
let f1 = 1

let fibSprite0 = sprites.create(img`.`, 0)
let cx = scene.screenWidth() / 2
let cy = scene.screenHeight() / 2

fibSprite0.top += 20
game.onUpdateInterval(1000, function () {
    if (repeat > 0) {
        f0 = f1
        f1 = f
        f = f1 + f0
        info.setScore(f)
        repeat += -1
        fibSquare = image.create(f, f)
        fibSquare.fillRect(0, 0, f, f, clr)
        clr += 1
        fibSprite = sprites.create(fibSquare, 0)
        if (rotate == 0) {
            fibSprite.top = fibSprite0.bottom
            fibSprite.left = fibSprite0.left
            rotate += 1
        } else if (rotate == 1) {
            fibSprite.bottom = fibSprite0.bottom
            fibSprite.left = fibSprite0.right
            rotate += 1
        } else if (rotate == 2) {
            fibSprite.bottom = fibSprite0.top
            fibSprite.right = fibSprite0.right
            rotate += 1
        } else if (rotate == 3) {
            fibSprite.top = fibSprite0.top
            fibSprite.right = fibSprite0.left
            rotate = 0
        }
        drawArc()
        fibSprite0 = fibSprite
    }
})

function drawArc() {
    // draw a circle arc using random dots!
    for (let i = 0; i < 100000; i++) {
        x = randint(0, f)
        y = randint(0, f)
        // test if the point will draw the circle
        if (x * x + y * y >= (f - 1) ** 2 && x * x + y * y < (f + 1) ** 2) {
            if (rotate == 0) {
                x = f - x
                y = f - y
            } else if (rotate == 1) {
                x = f - x
            } else if (rotate == 3) {
                y = f - y
            }
            fibSquare.setPixel(x, y, 1)
        }
    }
}

controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    cx += -20
    scene.centerCameraAt(cx, cy)
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    cx += 20
    scene.centerCameraAt(cx, cy)
})
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    cy += -15
    scene.centerCameraAt(cx, cy)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    cy += 15
    scene.centerCameraAt(cx, cy)
})
```