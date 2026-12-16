# Imagen

Una imagen está formada por un número de filas y columnas de píxeles de colores que juntos forman una imagen rectangular. Un _píxel_ es un único punto de color de la imagen.

Las imágenes son bidimensionales, es decir, tienen una altura y una anchura conocidas. Cuando se declara o se crea una imagen, la altura y la anchura se fijan mediante la _disposición_ de la imagen o como parámetros del método [create](/reference/images/create).

## Disposición de la imagen

_Declaras_ una imagen creando una disposición. En JavaScript, esto se hace con la declaración de cadena ``img'...'``. Los píxeles son caracteres sueltos dentro de la cadena.

### Imagen sin tamaño

Una imagen sin tamaño no tiene ni altura ni anchura ni píxeles, así que la cadena **img** es simplemente ``img''``.

```typescript
let emptyImage = img``
```

También puedes usar [create](/reference/images/create) para crear otra imagen sin tamaño y sin píxeles.

```blocks
let emptyImage1 = img``
let emptyImage2 = image.create(0, 0)
```

Una imagen sin tamaño no es muy útil, por eso MakeCode le da en realidad un tamaño si la declaras sin tamaño.

### Imágenes con tamaño

Para crear una imagen con tamaño, simplemente pones los caracteres de los píxeles en las filas de la cadena **img**. Una imagen de 1 píxel de alto y 1 píxel de ancho (1 x 1) se ve así:

```typescript
let oneByOne = img`.`
```

Una imagen de 2 x 2 píxeles se declara así:

```typescript
let twoBytwo = img`
. .
. .
`
```

Aquí las tienes como bloques:

```blocks
let oneByOne = img`.`
let twoBytwo = img`
. .
. .
`
```

Te darás cuenta de que se ven iguales. Es porque los colores de los píxeles no están fijados y, por eso, las imágenes están vacías.

Las imágenes no tienen que ser exactamente cuadradas. La altura y la anchura pueden ser distintas. Aquí tienes una imagen de 6 x 2 píxeles:

```typescript
let sixByTwo = img`
. . . . . .
. . . . . .
`
```

## Fijar píxeles

### Píxeles transparentes

Un valor de píxel `.` significa un píxel vacío. Este píxel no tiene color, y esa _posición_ de píxel en la imagen es _transparente_. Transparente significa que, si esta imagen está encima de otra imagen con un color de píxel (se superponen), el color del píxel de la imagen de abajo se ve a través de la imagen de arriba.

### Colores de los píxeles

Además del píxel vacío o transparente `.`, hay 16 píxeles de color que puedes usar. Están asignados a los colores de una _paleta_. Una paleta es un grupo de colores entre los que puedes elegir. Los colores se eligen con una sola cifra o una letra. Por ejemplo, la paleta estándar usa estos colores:

* `.`: vacío o transparente
* `0`: transparente
* `1`: blanco
* `2`: azul claro
* `3`: azul medio
* `4`: azul oscuro
* `5`: violeta
* `6`: verde claro
* `7`: verde oliva
* `8`: marrón
* `9`: turquesa
* `a`: rojo
* `b`: lila
* `c`: rosa
* `d`: naranja
* `e`: amarillo
* `f`: negro

Una imagen de 1 x 1 con un píxel rojo se declara así:

```typescript
let oneRed = img`a`
```

Como bloque se ve así:

```block
let oneRed = img`a`
```

Podemos crear una imagen de 4 x 4 que use todos los colores:

```typescript
let allColors = img`
0 1 2 3
4 5 6 7
8 9 a b
c d e f
`
```

Esta es la misma imagen como bloque:

```block
let allColors = img`
0 1 2 3
4 5 6 7
8 9 a b
c d e f
`
```

## Transparencia y superposición

Veamos cómo funciona la transparencia en las imágenes. Un `.` significa que un píxel es transparente. En una imagen solo se muestran los píxeles con color, y los píxeles de color de una imagen que está debajo se ven a través. Para demostrarlo, creamos dos imágenes del mismo tamaño y ponemos una con algunos píxeles transparentes encima de otra sin píxeles transparentes.

Nuestra primera imagen es un círculo verde en un rectángulo de 8 x 8. Todos los píxeles alrededor del círculo son transparentes.

```typescript
let greenBall = img`
. . . . . . . .
. . . 6 6 . . .
. . 6 6 6 6 . .
. 6 6 6 6 6 6 .
. 6 6 6 6 6 6 .
. . 6 6 6 6 . .
. . . 6 6 . . .
. . . . . . . .
`
```

La otra imagen tiene el mismo tamaño, pero solo tiene píxeles amarillos.

```blocks
let greenBall = img`
. . . . . . . .
. . . 6 6 . . .
. . 6 6 6 6 . .
. 6 6 6 6 6 6 .
. 6 6 6 6 6 6 .
. . 6 6 6 6 . .
. . . 6 6 . . .
. . . . . . . .
`

let yellowSquare = img`
e e e e e e e e
e e e e e e e e
e e e e e e e e
e e e e e e e e
e e e e e e e e
e e e e e e e e
e e e e e e e e
e e e e e e e e
e e e e e e e e
`
```

Si pones la imagen del círculo verde justo encima del cuadrado amarillo, verás que el amarillo de la imagen de abajo no queda tapado por los píxeles transparentes de la imagen de arriba.

```sim
let greenBall = img`
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . 6 6 6 6 . . . . . . 
. . . . 6 6 6 6 6 6 6 6 . . . . 
. . . 6 6 6 6 6 6 6 6 6 6 . . . 
. . . 6 6 6 6 6 6 6 6 6 6 . . . 
. . 6 6 6 6 6 6 6 6 6 6 6 6 . . 
. . 6 6 6 6 6 6 6 6 6 6 6 6 . . 
. . 6 6 6 6 6 6 6 6 6 6 6 6 . . 
. . 6 6 6 6 6 6 6 6 6 6 6 6 . . 
. . . 6 6 6 6 6 6 6 6 6 6 . . . 
. . . 6 6 6 6 6 6 6 6 6 6 . . . 
. . . . 6 6 6 6 6 6 6 6 . . . . 
. . . . . . 6 6 6 6 . . . . . . 
. . . . . . . . . . . . . . . . 
. . . . . . . . . . . . . . . . 
`
let yellowSquare = image.create(16, 16)
yellowSquare.fill(14)

let yellowSprite = sprites.create(yellowSquare)
let greenSprite = sprites.create(greenBall)
```

## Fijar píxeles en posiciones

También puedes crear tus imágenes mientras se ejecuta tu programa (de forma dinámica). Para ello, fijas con código el color de un píxel en su posición. Los píxeles se indican por su fila (valor ``x``) y su columna (valor ``y``) en la imagen. Podrías crear una imagen vacía y diseñar una parte o toda la imagen fijando colores de píxeles en tu código. Vamos a crear una caja de 32 x 32 creando una imagen vacía y dibujando después un borde naranja a su alrededor.

```blocks
let orangeBox = image.create(32, 32)
for (let i = 0; i < 32; i++) {
    orangeBox.setPixel(0, i, 13)
    orangeBox.setPixel(i, 0, 13)
    orangeBox.setPixel(i, 31, 13)
    orangeBox.setPixel(31, i, 13)
}
let boxSprite = sprites.create(orangeBox)
```

Con las funciones de [imagen](/reference/images) puedes hacer operaciones de píxeles más complejas, por ejemplo rellenar y dibujar formas.

## Véase también

[imagen](/reference/images)
