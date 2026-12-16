# Funciones

Las funciones son las piezas básicas de los programas. Así creas de forma muy sencilla una función que suma dos números:

```typescript
// Named function
function add(x : number, y : number): number {
    return x + y;
}

let sum = add(1, 2);
```

### ~ hint

#### Tipos de parámetros

Tienes que indicar un [tipo](/javascript/types) para cada parámetro de la función.

### ~

Las funciones pueden acceder a variables que están fuera del cuerpo de la función. Se dice entonces que las `capture` (capturan).

```typescript
let z = 100;

function addToZ(x: number, y: number) {
    return x + y + z;
}

let sum = addToZ(1, 2);
```

Añadamos un tipo de retorno a nuestra función add:

```typescript
function add(x: number, y: number): number {
    return x + y;
}
```

TypeScript puede averiguar el tipo de retorno a partir de las instrucciones return, así que en muchos casos puedes omitirlo.

## Parámetros opcionales y por defecto

El número de argumentos que se pasan a una función tiene que coincidir con el número de parámetros que espera la función.

```typescript-ignore
function buildName(firstName: string, lastName: string) {
    return firstName + " " + lastName;
}

let result1 = buildName("Bob");                  // error, too few parameters
let result2 = buildName("Bob", "Adams", "Sr.");  // error, too many parameters
let result3 = buildName("Bob", "Adams");         // ah, just right
```

En JavaScript todos los parámetros son opcionales y se pueden omitir. En ese caso, su valor es `undefined`. En TypeScript lo conseguimos añadiendo un `?` al final de los parámetros que queremos que sean opcionales. Por ejemplo, supongamos que queremos que el parámetro del apellido de arriba sea opcional:

```typescript-ignore
function buildName(firstName: string, lastName?: string) {
    if (lastName)
        return firstName + " " + lastName;
    else
        return firstName;
}

let result1 = buildName("Bob");                  // works correctly now
let result2 = buildName("Bob", "Adams", "Sr.");  // error, too many parameters
let result3 = buildName("Bob", "Adams");         // ah, just right
```

Todos los parámetros opcionales tienen que ir detrás de los obligatorios. Si quisiéramos que el nombre fuera opcional en lugar del apellido, tendríamos que cambiar el orden de los parámetros de la función y poner el nombre al final de la lista.

En TypeScript también podemos indicar un valor que tomará el parámetro si no se pasa o si es `undefined`. A esto se le llama parámetro inicializado por defecto. Tomemos el ejemplo anterior y pongamos el apellido por defecto en `"Smith"`.

```typescript-ignore
function buildName(firstName: string, lastName = "Smith") {
    return firstName + " " + lastName;
}

let result1 = buildName("Bob");                  // works correctly now, returns "Bob Smith"
let result2 = buildName("Bob", undefined);       // still works, also returns "Bob Smith"
let result3 = buildName("Bob", "Adams", "Sr.");  // error, too many parameters
let result4 = buildName("Bob", "Adams");         // ah, just right
```

Los parámetros inicializados por defecto que van después de todos los obligatorios se tratan como opcionales y, igual que los parámetros opcionales, se pueden omitir al llamar a la función. Esto significa que los parámetros opcionales y los parámetros por defecto del final tienen el mismo tipo, así que las dos funciones

```typescript
function buildName(firstName: string, lastName?: string) {
    // ...
}
```

y

```typescript
function buildName(firstName: string, lastName = "Smith") {
    // ...
}
```

tienen el mismo tipo `(firstName: string, lastName?: string) => string`. El valor por defecto de `lastName` desaparece del tipo, y solo queda el hecho de que el parámetro es opcional.

A diferencia de los parámetros opcionales simples, los parámetros inicializados por defecto *no tienen que* ir después de los obligatorios. Si un parámetro inicializado por defecto va antes de uno obligatorio, tienes que pasar `undefined` de forma explícita para obtener el valor por defecto. Por ejemplo, podríamos escribir nuestro último ejemplo con un solo valor por defecto para `firstName`:

```typescript-ignore
function buildName(firstName = "Will", lastName: string) {
    return firstName + " " + lastName;
}

let result1 = buildName("Bob");                  // error, too few parameters
let result2 = buildName("Bob", "Adams", "Sr.");  // error, too many parameters
let result3 = buildName("Bob", "Adams");         // okay and returns "Bob Adams"
let result4 = buildName(undefined, "Adams");     // okay and returns "Will Adams"
```

## Funciones flecha

Las funciones flecha (arrow functions), también llamadas funciones *lambda*, son una forma corta de escribir funciones. Se usan mucho en muchas API como manejadores de eventos. Por ejemplo:

```typescript
function foo(handler: Action) {
    // call handler ...
}

foo(() => { // arrow function!
   // do something
})
```

A menudo, una función como `foo()` guarda la función flecha `handler` en una variable para ejecutar su código más tarde, cuando se cumpla una condición. Las funciones flecha son una especie de atajo para dar código extra sin tener que escribir una función formal aparte. Por eso las funciones flecha o lambda se consideran funciones "anónimas".

[Leer más sobre las funciones flecha...](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions)

## Funciones anónimas

Las funciones anónimas se usan igual que las funciones flecha. Se llaman "anónimas" porque la función no tiene nombre y no se llama por un nombre. La función se recuerda por su *referencia*. Es decir, o bien una variable guarda la función, o bien la función se usa directamente ("en línea").

Aquí tienes un ejemplo parecido al de las funciones flecha, pero esta vez la función `foo()` usa directamente una función anónima:

```typescript
function foo(handler: Action) {
    // call handler ...
}

foo(function() { // use an inline function
   // do something
})
```

También puedes guardar la función en una variable y usar esa variable como referencia a la función anónima:

```typescript
function foo(handler: Action) {
    // call handler ...
}

let anon = function() { // anonymous function, set it to a variable
    // do something
}

foo(anon)
```
