# Círculos de Bresenham

En los gráficos por computadora solo hay un número limitado de píxeles para representar formas y objetos. Además, no existen píxeles parciales o fraccionarios para dibujar parte de una línea con coordenadas que no sean números enteros. Para mostrar en la pantalla una línea generada por una función matemática, hay que aproximar con un píxel el punto real de la línea. Los píxeles solo pueden colocarse en las posiciones disponibles de las filas y columnas de la pantalla.

## Algoritmo de Bresenham

Al principio de la historia de los gráficos por computadora se creó un método para decidir cómo dibujar los píxeles de los puntos de una línea real. Se llama _algoritmo de Bresenham_. El método decide dónde colocar un píxel averiguando qué posición de la pantalla es la mejor estimación, o aproximación, de un punto de la línea. En el caso de los círculos, una función del círculo puede generar valores de **Y** a partir de valores de **X** que empiezan en el centro del círculo y continúan hasta que **X** es igual al radio del círculo. Quizá recuerdes que la ecuación del círculo es:

```
X^2 + Y^2 = RADIUS^2
```

Por supuesto, para cada **X** podemos calcular cuánto vale **Y** con estos bloques:

```block
let X = 0
let RADIUS = 0
let Y = 0
Y = Math.sqrt(RADIUS ** 2 - X ** 2)
```

### El parámetro de decisión

El problema es que el valor real de **Y** no siempre es un número entero, y tenemos que decidir qué valor entero es el mejor para **Y**.

En la imagen de abajo puedes ver que se ha dibujado un píxel a la izquierda y que hay dos opciones para dibujar el siguiente píxel: el píxel azul por encima de la línea o el píxel rojo por debajo.

![](https://cdn.makecode.com/blob/49f2ae0d24366ba7f84cc53329afd7c3dc422bc0/static/graphics-math/bresenham-circle/decision-points.jpg)

El objetivo es elegir el píxel que esté más cerca del borde del círculo real. Para decidir cuál de las dos opciones es mejor para la siguiente posición, se crea algo llamado _parámetro de decisión_. Verás que las longitudes de las líneas azul y roja son distintas de la longitud de la línea del radio. Estas longitudes se comparan con el radio del círculo para obtener un error de radio para cada una de las dos opciones. El parámetro de decisión es la combinación de los dos errores de radio y resulta ser un número negativo o positivo. Si es negativo, se elige el píxel azul. Si es positivo, se usa el píxel rojo.

Para indicar la posición del píxel actual añadimos la letra ``i`` a los nombres de las coordenadas ``(X, Y)``, de modo que quedan así: ``(Xi, Yi)``. Para nombrar la siguiente posición de píxel usamos la letra ``j`` con la coordenada. 

Si el píxel actual está en ``(Xi, Yi)``, entonces el píxel azul está en ``(Xi + 1, Yi)``. El píxel rojo, por tanto, está en ``(Xi + 1, Yi - 1)``. Así que, para estos píxeles, sabemos que ``Xj = Xi + 1`` tanto para el píxel azul como para el rojo, ``Yj = Yi`` para el píxel azul e ``Yj = Yi - 1`` para el píxel rojo.

El parámetro de decisión se crea sumando los errores de las dos opciones de píxel. La cantidad de error es la diferencia entre el cuadrado del radio del círculo y los cuadrados de las distancias de las coordenadas a las opciones de píxel: ``X^2 + y^2 - radius^2``. 

Usando esta expresión del error, los errores de los píxeles azul y rojo son:

* Error del píxel azul: ``(Xi + 1)^2 + Yi^2 - radius^2``
* Error del píxel rojo: ``(Xi + 1)^2 + (Yi - 1)^2 - radius^2``

Llamamos a nuestro parámetro de decisión con la letra ``D``. Igual que con los nombres de las coordenadas, el ``D`` actual es ``Di`` y el siguiente valor se llama ``Dj``.

Cuando se suma el error del píxel azul al error del píxel rojo, combinando todos los términos, el valor de ``Di`` queda así:

* La ecuación del parámetro ``Di`` = ``2 * (Xi + 1)^2 + Yi^2 + (Yi - 1)^2 - 2 * radius^2``

Este es, por tanto, el valor del parámetro de decisión para la opción de píxel actual. Para obtener un valor de ``Dj`` para la siguiente opción de píxel, basta con sustituir ``Yi`` por ``Yj`` y usar este truco: sustituir ``Xi`` por ``Xi + 1``:

* La ecuación del parámetro ``Dj`` = ``2 * (Xi + 2)^2 + Yj^2 + (Yj - 1)^2 - 2 * radius^2``

### Evaluación de la decisión

Cuando el píxel azul es el más cercano al borde real del círculo, sabemos que el parámetro de decisión será negativo, porque la distancia positiva por encima del círculo es menor que la distancia negativa del píxel rojo por debajo. En el caso contrario, el píxel rojo es el más cercano al círculo cuando el parámetro de decisión es positivo. Esto se debe a que la distancia negativa respecto al círculo es menor que la distancia positiva del píxel azul de arriba.

![](https://cdn.makecode.com/blob/2c1561301d11e4fce6a363e511b7032719643725/static/graphics-math/bresenham-circle/error-spans.jpg)

Para el error de píxel que se muestra en la imagen, se elegirá el píxel azul, ya que puedes ver que está más cerca y que el valor de los dos errores combinados es negativo.

La forma de calcular el parámetro de decisión para la siguiente opción de píxel (``Dj``) es usar ``Di`` dos veces en la ecuación de ``Dj``. Se suma una vez en su forma desconocida (usando solo el símbolo ``Di``) y luego se resta en su forma desarrollada (usando la expresión de ``Di`` mostrada arriba). Esto no rompe la ecuación de ``Dj``, ya que ``Dj = Di + (expresión de Dj) - (expresión de Di)``. Los pasos para llegar a la forma final de ``Dj`` no se muestran, porque hay muchos términos y hace falta simplificar la expresión.

Resulta que la ecuación de ``Dj`` tiene dos formas según ``Di`` sea negativo o positivo. El caso negativo significa que en la ecuación se usan los términos de la coordenada del píxel azul. Los términos de la coordenada del píxel rojo se usan cuando ``Di`` es positivo. Esto nos da dos formas sencillas de calcular ``Dj``:

* ``Di <= 0``: ``Dj = Di + 4 * Xi + 6``
```block
let x = 0
let d = 0
d += 4 * x + 6
```
* ``Di > 0``: ``Dj = Di + 4 * (Xi - Yi) + 10``
```block
let x = 0, y = 0, d = 0
d += 4 * (x -y) + 10
```

## Programa de círculos de Bresenham

El programa dibuja nuevos círculos con un radio que aumenta o disminuye. El valor de ``x`` va de `0` a ``radius`` para elegir los píxeles de solo un octavo del círculo, un _octante_. Los píxeles de los otros 7 octantes correspondientes se dibujan aprovechando las propiedades de simetría del círculo.

![](https://cdn.makecode.com/blob/f9d74350c391133e5a10c9be94c63ae1de4a68dd/static/graphics-math/bresenham-circle/octants.jpg)

El parámetro de decisión se fija en un valor inicial donde ``Xi = 0`` e ``Yi = radius``. Usando estos valores en la ecuación de ``Di`` obtenemos: ``Di = 3 - 2 * radius``. Tanto la elección del píxel como el cálculo de ``Dj`` se hacen en las condiciones ``Di <= 0`` o ``Di > 0``.

```blocks
let x = 0
let y = 0
let d = 0
let cx = 31
let cy = 31
let radius = 0
let grow = true
let circleSprite: Sprite = null
let circle: Image = null
circle = image.create(64, 64)
circleSprite = sprites.create(circle, 0)

forever(function () {
    circle.fill(6)
    d = 3 - 2 * radius
    x = 0
    y = radius

    while (x <= y) {
        circle.setPixel(cx + x, cy + y, 4)
        circle.setPixel(cx + x, cx - y, 4)
        circle.setPixel(cx - x, cx + y, 4)
        circle.setPixel(cx - x, cy - y, 4)
        circle.setPixel(cx + y, cy + x, 4)
        circle.setPixel(cx + y, cy - x, 4)
        circle.setPixel(cx - y, cy + x, 4)
        circle.setPixel(cx - y, cy - x, 4)
        if (d <= 0) {
            d += 4 * x + 6
        } else {
            y += -1
            d += 4 * (x - y) + 10
        }
        x += 1
    }

    if (grow) {
        radius += 1
    } else {
        radius -= 1
    }
    if (radius > 31) {
        grow = false
    } else if (radius < 1) {
        grow = true
    }
    pause(100)
})
```