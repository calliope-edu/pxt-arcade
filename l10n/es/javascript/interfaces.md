# Interfaces

La forma más fácil de entender cómo funcionan las interfaces es con un ejemplo sencillo:

```ts
function printLabel(labelledObj: { label: string }) {
    console.log(labelledObj.label);
}

let myObj = {size: 10, label: "Size 10 Object"};
printLabel(myObj);
```

El comprobador de tipos revisa la llamada a `printLabel`.
La función `printLabel` tiene un único parámetro que exige que el objeto que se pasa tenga una propiedad llamada `label` de tipo cadena.
Fíjate en que nuestro objeto en realidad tiene más propiedades, pero el compilador solo comprueba que estén *al menos* las exigidas y que tengan los tipos exigidos.
En algunos casos TypeScript no es tan permisivo; lo veremos enseguida.

Podemos escribir el mismo ejemplo otra vez y usar esta vez una interfaz para describir el requisito de que tiene que haber una propiedad `label` de tipo cadena:

```ts
interface LabelledValue {
    label: string;
}

function printLabel(labelledObj: LabelledValue) {
    console.log(labelledObj.label);
}

let myObj = {size: 10, label: "Size 10 Object"};
printLabel(myObj);
```

La interfaz `LabelledValue` es un nombre con el que ahora podemos describir el requisito del ejemplo anterior.
Sigue representando una única propiedad llamada `label` de tipo cadena.
Fíjate en que no hemos tenido que indicar expresamente que el objeto que se pasa a `printLabel` implementa esta interfaz, como podría hacer falta en otros lenguajes.
Aquí solo cuenta la forma. Si el objeto que pasamos a la función cumple los requisitos indicados, está permitido.

Merece la pena mencionar que el comprobador de tipos no exige un orden concreto de las propiedades, solo que las propiedades exigidas por la interfaz estén presentes y tengan el tipo exigido.

## Propiedades opcionales

No todas las propiedades de una interfaz tienen que ser obligatorias.
Algunas solo existen en ciertas condiciones o no existen en absoluto.
Estas propiedades opcionales son populares en patrones como los "objetos de opciones" (option bags), en los que pasas a una función un objeto con solo unas pocas propiedades definidas.

Aquí tienes un ejemplo de este patrón:

```ts
interface SquareConfig {
    color?: string;
    width?: number;
}

function createSquare(config: SquareConfig): {color: string; area: number} {
    let newSquare = {color: "white", area: 100};
    if (config.color) {
        newSquare.color = config.color;
    }
    if (config.width) {
        newSquare.area = config.width * config.width;
    }
    return newSquare;
}

let mySquare = createSquare({color: "black"});
```

Las interfaces con propiedades opcionales se escriben de forma parecida a otras interfaces, y cada propiedad opcional se marca en la declaración con un `?` al final del nombre de la propiedad.

La ventaja de las propiedades opcionales es que puedes describir estas propiedades que quizá existan y, aun así, impedir que se usen propiedades que no forman parte de la interfaz.
Por ejemplo, si hubiéramos escrito mal el nombre de la propiedad `color` en `createSquare`, recibiríamos un mensaje de error:

```ts
interface SquareConfig {
    color?: string;
    width?: number;
}

function createSquare(config: SquareConfig): { color: string; area: number } {
    let newSquare = {color: "white", area: 100};
    if (config.color) {
        // Error: Property 'clor' does not exist on type 'SquareConfig'
        newSquare.color = config.clor;
    }
    if (config.width) {
        newSquare.area = config.width * config.width;
    }
    return newSquare;
}

let mySquare = createSquare({color: "black"});
```

## Comprobación de propiedades sobrantes

En nuestro primer ejemplo con interfaces, TypeScript nos dejó pasar `{ size: number; label: string; }` a algo que solo esperaba `{ label: string; }`.
Además, acabamos de conocer las propiedades opcionales y hemos visto lo útiles que son en los llamados "objetos de opciones".

Pero si combinas las dos cosas sin cuidado, puedes meterte en problemas igual que en JavaScript.
Tomemos, por ejemplo, nuestro último ejemplo con `createSquare`:

```ts
interface SquareConfig {
    color?: string;
    width?: number;
}

function createSquare(config: SquareConfig): { color: string; area: number } {
    let newSquare = {color: "white", area: 100};
    if (config.color) {
        newSquare.color = config.color;
    }
    if (config.width) {
        newSquare.area = config.width * config.width;
    }
    return newSquare;
}

let mySquare = createSquare({ colour: "red", width: 100 });
```

Fíjate en que el argumento que se pasa a `createSquare` está escrito *`colour`* en lugar de `color`.
En JavaScript puro, algo así falla sin avisar.

Podrías decir que este programa tiene los tipos correctos, porque las propiedades `width` son compatibles, no hay ninguna propiedad `color` y la propiedad extra `colour` no importa.

Pero TypeScript supone que este código probablemente tiene un error.
Los literales de objeto se tratan de forma especial y pasan por una *comprobación de propiedades sobrantes* cuando se asignan a otras variables o se pasan como argumentos.
Si un literal de objeto tiene propiedades que el "tipo de destino" no tiene, obtienes un error.

```ts
// error: 'colour' not expected in type 'SquareConfig'
let mySquare = createSquare({ colour: "red", width: 100 });
```

## Tipos de función

Las interfaces pueden describir las muchas formas distintas que pueden tener los objetos de JavaScript.
Además de objetos con propiedades, las interfaces también pueden describir tipos de función.

Para describir un tipo de función con una interfaz, le damos a la interfaz una firma de llamada.
Es como una declaración de función en la que solo se indican la lista de parámetros y el tipo de retorno. Cada parámetro de la lista necesita un nombre y un tipo.

```ts
interface SubstrFunc {
    (source: string, index: number): string;
}
```

Una vez definida, podemos usar esta interfaz de tipo de función como otras interfaces.
Aquí mostramos cómo crear una variable de un tipo de función y asignarle un valor de función del mismo tipo.

```ts
let mySearch: SubstrFunc;
mySearch = function (src: string, index: number): string {
    return src.substr(index)
}
```

Para que los tipos de función pasen la comprobación de tipos, los nombres de los parámetros no tienen que coincidir.
Por ejemplo, también podríamos haber escrito el ejemplo anterior así:

```ts
let mySearch: SubstrFunc;
mySearch = function (src: string, i: number): string {
    return src.substr(i)
}
```

Los parámetros de función se comprueban uno a uno, comparando los tipos en cada posición de parámetro correspondiente.
Si no quieres indicar ningún tipo, el tipado contextual de TypeScript puede deducir los tipos de los argumentos, porque el valor de función se asigna directamente a una variable de tipo `SubstrFunc`.
También el tipo de retorno de nuestra expresión de función se deduce aquí de los valores que devuelve (aquí `false` y `true`).
Si la expresión de función hubiera devuelto números o cadenas, el comprobador de tipos nos habría avisado de que el tipo de retorno no encaja con el tipo de retorno descrito en la interfaz `SubstrFunc`.

```ts
let mySearch: SubstrFunc;
mySearch = function (src, i): string {
    return src.substr(i)
}
```

Fíjate en que también puedes indicar un tipo de función (sin interfaz) de forma equivalente así:
```ts
type SubstrFunc = (source: string, index: number) => string;
```

## Tipos de clase

### Implementar una interfaz

Uno de los usos más habituales de las interfaces en lenguajes como C# y Java, obligar expresamente a que una clase cumpla un contrato determinado, también es posible en TypeScript.

```ts
type Date = number

interface ClockInterface {
    currentTime: Date;
}

class Clock implements ClockInterface {
    currentTime: Date;
    constructor(h: number, m: number) { }
}
```

En una interfaz también puedes describir métodos que se implementan en la clase, como hacemos en el siguiente ejemplo con `setTime`:

```ts

type Date = number

interface ClockInterface {
    currentTime: Date;
    setTime(d: Date): void;
}

class Clock implements ClockInterface {
    currentTime: Date;
    setTime(d: Date) {
        this.currentTime = d;
    }
    constructor(h: number, m: number) { }
}
```

Las interfaces describen la parte pública de la clase, no la pública y la privada.
Por eso no puedes usarlas para comprobar si una clase tiene también ciertos tipos en la parte privada de la instancia.

## Extender interfaces

Igual que las clases, las interfaces también pueden extenderse unas a otras.
Así puedes pasar los miembros de una interfaz a otra, lo que te da más flexibilidad para dividir tus interfaces en piezas reutilizables.

```ts
interface Shape {
    color: string;
}

interface Square extends Shape {
    sideLength: number;
}

let square = <Square>{ color: "blue", sideLength: 10 }
```

Una interfaz puede extender varias interfaces y formar así una combinación de todas ellas.

```ts
interface Shape {
    color: string;
}

interface PenStroke {
    penWidth: number;
}

interface Square extends Shape, PenStroke {
    sideLength: number;
}

let square = <Square>{ color: "blue", sideLength: 10, penWidth: 5.0}
```

## Tipos híbridos

### ~hint

Static TypeScript no permite por ahora tipos híbridos como los que se describen abajo.

### ~

Como ya hemos dicho, las interfaces pueden describir los variados tipos que aparecen en JavaScript real.
Por la naturaleza dinámica y flexible de JavaScript, a veces te encontrarás con
un objeto que funciona como combinación de algunos de los tipos descritos arriba.

Un ejemplo es un objeto que sirve a la vez como función y como objeto con propiedades extra:

```ts
interface Counter {
    (start: number): string;
    interval: number;
    reset(): void;
}

function getCounter(): Counter {
    let counter = <Counter>function (start: number) { };
    counter.interval = 123;
    counter.reset = function () { };
    return counter;
}

let c = getCounter();
c(10);
c.reset();
c.interval = 5.0;
```

Si trabajas con JavaScript de terceros, puede que tengas que usar patrones como el de arriba para describir por completo la forma del tipo.

## Interfaces que extienden clases

### ~hint

Static TypeScript no permite por ahora interfaces que extiendan clases, como se describe abajo.

### ~

Cuando un tipo de interfaz extiende un tipo de clase, hereda los miembros de la clase, pero no sus implementaciones.
Es como si la interfaz hubiera declarado todos los miembros de la clase sin dar ninguna implementación.
Las interfaces incluso heredan los miembros privados y protegidos de una clase base.
Esto significa que, si creas una interfaz que extiende una clase con miembros privados o protegidos, ese tipo de interfaz solo lo puede implementar esa clase o una de sus subclases.

Esto es útil cuando tienes una gran jerarquía de herencia, pero quieres indicar que tu código solo funciona con subclases que tienen ciertas propiedades.
Las subclases no tienen que tener nada que ver entre sí, aparte de la clase base común.
Por ejemplo:

```ts
class Control {
    private state: any;
}

interface SelectableControl extends Control {
    select(): void;
}

class Button extends Control {
    select() { }
}

class TextBox extends Control {
    select() { }
}

class Image {
    select() { }
}

class Location {
    select() { }
}
```

En el ejemplo de arriba, `SelectableControl` contiene todos los miembros de `Control`, incluida la propiedad privada `state`.
Como `state` es un miembro privado, solo los descendientes de `Control` pueden implementar la interfaz `SelectableControl`.
Porque solo los descendientes de `Control` tienen un miembro privado `state` que viene de la misma declaración, y eso es necesario para que los miembros privados sean compatibles.

Dentro de la clase `Control` se puede acceder al miembro privado `state` a través de una instancia de `SelectableControl`.
En la práctica, un `SelectableControl` se comporta como un `Control` del que se sabe que tiene un método `select`.
Las clases `Button` y `TextBox` son subtipos de `SelectableControl` (porque las dos heredan de `Control` y tienen un método `select`), pero las clases `Image` y `Location` no.
