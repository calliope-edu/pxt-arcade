# Definición de función

El nombre, los argumentos y el código de una función.

```block
function doSomething(){}
```

Con una función puedes crear un trozo de código que puedes reutilizar en tu programa. Es práctico porque
puedes meter en una función el código que quieres usar una y otra vez. En lugar de copiar el mismo código en muchos
lugares de tu programa, puedes usar una función creada por ti, y todo el código que contiene se usa como un único
bloque.

## La palabra _function_

Todas las definiciones de funciones empiezan con la palabra **function**. Significa que aquí empieza la definición.

```typescript
function myFunction() {
}
```

## Nombre

Una función tiene un _nombre_ único. Además, le das a la función un nombre que dé una idea de lo que
hace el código de la función. Si quieres crear una función que ponga todos los LED en verde, podrías
llamarla **setAllGreen**. Así, tú y cualquiera que mire tu código tendréis una idea de lo que
va a hacer la función.

```blocks
function setAllGreen() {
    let lightsOn = true
}
```

Si tuvieras funciones llamadas **function1**, **function2** y **function3**, serían únicas, pero
la próxima vez que miraras tu código seguramente ya no sabrías qué hace cada una. Por eso es
mejor dar a tus funciones nombres que te digan qué debe hacer el código que contienen.

## Valor de retorno

Una función puede [devolver](/types/function/return) un valor a tu programa. Un valor de retorno suele ser el resultado de un cálculo o el estado de una operación que ha ocurrido en tu función.

```blocks
function weAreHappy() {
    return true
}
```

## Parámetros

Si quieres pasar datos a tu función, puedes añadir uno o varios _parámetros_. Son valores que envías a la función. Dentro de la función, los parámetros funcionan como variables.

```blocks
function square(side: number) {
	return side * side
}
```

Una función también puede tener varios parámetros.

```blocks
function volume(side1: number, side2: number, side3: number) {
    return side1 * side2 * side3
}
```

Los parámetros pueden ser de distintos [tipos](/types). Por ejemplo, si quieres crear una función que una dos cadenas, podrías usar dos parámetros de cadena y un parámetro booleano que indique qué cadena va primero.

```blocks
function addStrings(stringA: string, stringB: string, first: boolean) {
    if (first) {
        return stringA + stringB
    } else {
        return stringB + stringA
    }
}
```

### ~ hint

#### Arrastrar el parámetro

En bloques, puedes arrastrar un parámetro fuera del bloque de la función y soltarlo como variable en el código dentro de la función.

Arrastra el parámetro ``||variables:message||`` fuera de la función **repeat**.

```block
function repeat(message: string) {
    let repeated = ""
    for (let index = 0; index < 3; index++) {
        repeated += "hello" + ", "
    }
}
```

Después úsalo como variable para sustituir la cadena **"hello"**.

```block
function repeat(message: string) {
    let repeated = ""
    for (let index = 0; index < 3; index++) {
        repeated += message + ", "
    }
}
```

### ~

## Cuerpo

El _cuerpo_ de la función es el código que hay dentro del bloque de la función. Aquí es donde la función hace su trabajo.

```blocks
let side = 25;
let square = 0;

function squared( ) {
    square = side * side;
}
```

## Ejemplo

Crea una función que calcule la media de las puntuaciones de un cuestionario guardadas en una lista.

```blocks
let scores = [9, 5, 3, 1, 6, 3, 5, 7];
let average = 0;

function averageScore( ) {
    let count = 0;
    for (let score of scores) {
        count += score;
    }
    average = count / scores.length;
}
```

## Véase también #seealso
 
[llamada](/types/function/call),
[return](/types/function/return)
