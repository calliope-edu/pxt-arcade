# Genéricos

Una gran parte del desarrollo de software consiste en construir componentes que no solo tengan API bien definidas y coherentes, sino que también sean reutilizables.
Los componentes que pueden trabajar tanto con los datos de hoy como con los de mañana te dan las posibilidades más flexibles para construir grandes sistemas de software.

En lenguajes como C# y Java, una de las herramientas más importantes para crear componentes reutilizables son los *genéricos*, es decir, la posibilidad de crear un componente que funcione con varios tipos en lugar de con uno solo.
Así, otras personas pueden usar estos componentes con sus propios tipos.

## Hola mundo de los genéricos

Empecemos con el "Hola mundo" de los genéricos: la función identidad.
La función identidad es una función que devuelve exactamente lo que se le pasa.
Puedes imaginarla parecida al comando `echo`.

Sin genéricos, tendríamos que darle un tipo concreto a la función identidad:

```ts
function identity(arg: number): number {
    return arg;
}
```

Necesitamos una forma de capturar el tipo del argumento para poder usarlo también para indicar qué se devuelve.
Para ello usamos una *variable de tipo*, una clase especial de variable que trabaja con tipos en lugar de con valores.

```ts
function identity<T>(arg: T): T {
    return arg;
}
```

Ahora hemos añadido a la función identidad una variable de tipo `T`.
Con esta `T` podemos capturar el tipo que indica quien la usa (por ejemplo, `number`), para usar esa información más tarde.
Aquí volvemos a usar `T` como tipo de retorno. Si te fijas bien, verás que se usa el mismo tipo para el argumento y para el tipo de retorno.
Así podemos meter la información de tipo en la función por un lado y sacarla por el otro.

Decimos que esta versión de la función `identity` es genérica porque funciona con distintos tipos.
Una vez escrita la función identidad genérica, podemos llamarla de dos formas.
La primera es pasarle a la función todos los argumentos, incluido el argumento de tipo:

```ts
let output = identity<string>("myString");  // type of output will be 'string'
```

Aquí fijamos `T` expresamente en `string` como uno de los argumentos de la llamada, marcado con `<>` alrededor de los argumentos en lugar de `()`.

La segunda forma quizá sea también la más habitual. Aquí usamos la *inferencia de argumentos de tipo*, es decir, queremos que el compilador fije automáticamente el valor de `T` según el tipo del argumento que pasamos:

```ts
let output = identity("myString");  // type of output will be 'string'
```

Fíjate en que no hemos tenido que pasar el tipo expresamente entre corchetes angulares (`<>`); el compilador simplemente ha mirado el valor `"myString"` y ha puesto `T` a su tipo.
La inferencia de argumentos de tipo ayuda a que el código sea más corto y fácil de leer, pero a veces tienes que pasar los argumentos de tipo expresamente, como en el ejemplo anterior, cuando el compilador no puede averiguar el tipo, algo que puede pasar en ejemplos más complejos.

## Trabajar con variables de tipo genéricas

Cuando empieces a usar genéricos, verás que, al crear funciones genéricas como `identity`, el compilador se asegura de que uses correctamente los parámetros con tipo genérico en el cuerpo de la función.
Es decir, tienes que tratar estos parámetros como si pudieran ser de cualquier tipo.

Tomemos nuestra función `identity` de antes:

```ts
function identity<T>(arg: T): T {
    return arg;
}
```

¿Y si en cada llamada también queremos mostrar en la consola la longitud del argumento `arg`?
Podríamos tener la tentación de escribir esto:

```ts
function loggingIdentity<T>(arg: T): T {
    console.log(arg.length.toString());  // Error: T doesn't have .length
    return arg;
}
```

Entonces el compilador da un error, porque usamos el miembro `.length` de `arg`, pero no hemos dicho en ningún sitio que `arg` tenga ese miembro.
Recuerda: antes dijimos que estas variables de tipo representan cualquier tipo. Así que alguien que use esta función podría pasar un `number`, que no tiene miembro `.length`.

Supongamos que en realidad queríamos que esta función trabajara con arreglos de `T` en lugar de directamente con `T`. Como trabajamos con arreglos, el miembro `.length` debería estar disponible.
Podemos describirlo igual que crearíamos arreglos de otros tipos:

```ts
function loggingIdentity<T>(arg: T[]): T[] {
    console.log(arg.length.toString());  // Array has a .length, so no more error
    return arg;
}
```

Puedes leer el tipo de `loggingIdentity` así: "La función genérica `loggingIdentity` recibe un parámetro de tipo `T` y un argumento `arg` que es un arreglo de `T`, y devuelve un arreglo de `T`".
Si pasamos un arreglo de números, recibimos un arreglo de números, porque `T` se vincula a `number`.
Así podemos usar nuestra variable de tipo genérica `T` como parte de los tipos con los que trabajamos, en lugar de como tipo completo, lo que nos da más flexibilidad.

También podemos escribir el ejemplo así:

```ts
function loggingIdentity<T>(arg: Array<T>): Array<T> {
    console.log(arg.length.toString());  // Array has a .length, so no more error
    return arg;
}
```

Puede que ya conozcas esta forma de escribir tipos de otros lenguajes.
En la siguiente sección te mostramos cómo crear tus propios tipos genéricos como `Array<T>`.

## Tipos genéricos

### ~hint
Static TypeScript no admite por ahora funciones genéricas como valores.
### ~

En las secciones anteriores creamos funciones identidad genéricas que funcionan con distintos tipos.
En esta sección vemos el tipo de las propias funciones y cómo crear interfaces genéricas.

El tipo de las funciones genéricas se ve igual que el de las funciones no genéricas, con los parámetros de tipo al principio, parecido a las declaraciones de funciones:

```ts
function identity<T>(arg: T): T {
    return arg;
}

let myIdentity: <T>(arg: T) => T = identity;
```

También podríamos haber usado otro nombre para el parámetro de tipo genérico en el tipo, siempre que coincidan el número de variables de tipo y su uso.

```ts
function identity<T>(arg: T): T {
    return arg;
}

let myIdentity: <V>(arg: V) => V = identity;
```

También podemos escribir el tipo genérico como firma de llamada de un tipo literal de objeto:

```ts
function identity<T>(arg: T): T {
    return arg;
}

let myIdentity: {<T>(arg: T): T} = identity;
```

Esto nos lleva a nuestra primera interfaz genérica.
Tomemos el literal de objeto del ejemplo anterior y movámoslo a una interfaz:

```ts
interface GenericIdentityFn {
    <T>(arg: T): T;
}

function identity<T>(arg: T): T {
    return arg;
}

let myIdentity: GenericIdentityFn = identity;
```

En un ejemplo parecido, quizá queramos convertir el parámetro genérico en un parámetro de toda la interfaz.
Así vemos sobre qué tipo(s) somos genéricos (por ejemplo, `Dictionary<string>` en lugar de solo `Dictionary`).
De este modo, el parámetro de tipo es visible para todos los demás miembros de la interfaz.

```ts
interface GenericIdentityFn<T> {
    (arg: T): T;
}

function identity<T>(arg: T): T {
    return arg;
}

let myIdentity: GenericIdentityFn<number> = identity;
```

Fíjate en que nuestro ejemplo ha cambiado un poco.
En lugar de describir una función genérica, ahora tenemos una firma de función no genérica que forma parte de un tipo genérico.
Cuando usamos `GenericIdentityFn`, ahora también tenemos que indicar el argumento de tipo correspondiente (aquí: `number`), y con ello fijamos lo que usa la firma de llamada subyacente.
Entender cuándo poner el parámetro de tipo directamente en la firma de llamada y cuándo en la propia interfaz te ayuda a describir qué aspectos de un tipo son genéricos.

Además de interfaces genéricas, también podemos crear clases genéricas.
Ten en cuenta que no se pueden crear enums ni espacios de nombres genéricos.

## Clases genéricas

Una clase genérica tiene una forma parecida a una interfaz genérica.
Las clases genéricas tienen una lista de parámetros de tipo genéricos entre corchetes angulares (`<>`) después del nombre de la clase.

```ts
class GenericNumber<T> {
    zeroValue: T;
    add: (x: T, y: T) => T;
}

let myGenericNumber = new GenericNumber<number>();
myGenericNumber.zeroValue = 0;
myGenericNumber.add = function(x, y) { return x + y; };
```

Este es un uso bastante literal de la clase `GenericNumber`, pero quizá te hayas dado cuenta de que nada la limita a usar solo el tipo `number`.
Podríamos haber usado `string` o incluso objetos más complejos.

```ts
class GenericNumber<T> {
    zeroValue: T;
    add: (x: T, y: T) => T;
}

let stringNumeric = new GenericNumber<string>();
stringNumeric.zeroValue = "";
stringNumeric.add = function (x, y) { return x + y; };

console.log(stringNumeric.add(stringNumeric.zeroValue, "test"));
```

Igual que con la interfaz, el parámetro de tipo en la propia clase hace que todas las propiedades de la clase trabajen con el mismo tipo.

## Restricciones genéricas

Como quizá recuerdes de un ejemplo anterior, a veces quieres escribir una función genérica que trabaje con un grupo de tipos de cuyas capacidades sabes algo.
En nuestro ejemplo `loggingIdentity` queríamos acceder a la propiedad `.length` de `arg`, pero el compilador no podía demostrar que todos los tipos tienen una propiedad `.length`, así que nos avisa de que no podemos suponerlo.

```ts
function loggingIdentity<T>(arg: T): T {
    console.log(arg.length.toString());  // Error: T doesn't have .length
    return arg;
}
```

En lugar de trabajar con cualquier tipo, queremos limitar esta función a todos los tipos
que también tengan la propiedad `.length`.
Mientras el tipo tenga ese miembro, lo aceptamos, pero como mínimo tiene que tenerlo.
Para ello tenemos que indicar nuestro requisito como una restricción de lo que puede ser T.

Para eso creamos una interfaz que describe nuestra restricción.
Aquí creamos una interfaz con una única propiedad `.length` y luego usamos esta interfaz y la palabra clave `extends` para indicar nuestra restricción:

```ts
interface Lengthwise {
    length: number;
}

function loggingIdentity<T extends Lengthwise>(arg: T): T {
    console.log(arg.length.toString());  // Now we know it has a .length property, so no more error
    return arg;
}
```

Como la función genérica ahora está restringida, ya no funciona con cualquier tipo:

```ts
loggingIdentity(3);  // Error, number doesn't have a .length property
```

En su lugar, tenemos que pasar valores cuyo tipo tenga todas las propiedades necesarias:

```ts
loggingIdentity({length: 10, value: 3});
```
