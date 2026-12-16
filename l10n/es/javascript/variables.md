# Declaraciones de variables

Deberías declarar una variable con la palabra clave `let`:

```typescript
let a = 10;
```

## `var` frente a `let`

En JavaScript, las variables se declaraban tradicionalmente siempre con la palabra clave `var`.

```typescript-ignore
var a = 10;
```

`var` tiene algunos [problemas](http://www.typescriptlang.org/docs/handbook/variable-declarations.html), y por eso se introdujeron las instrucciones `let`. Aparte de la palabra clave, las instrucciones `let` se escriben igual que las instrucciones `var`.

```typescript
let a = 10;
```

La diferencia importante no está en la sintaxis, sino en el significado, que vamos a ver ahora con más detalle.

### ~hint

¡¡¡Usa `let` en lugar de `var` para crear una variable nueva!!!

### ~

## Ámbito de bloque

Cuando una variable se declara con `let`, se aplica lo que algunos llaman *ámbito léxico* o *ámbito de bloque*. A diferencia de las variables declaradas con `var`, cuyo ámbito se extiende a toda la función que las contiene, las variables con ámbito de bloque no son visibles fuera del bloque más cercano que las contiene ni fuera de su bucle `for`.

```typescript-ignore
function f(input: boolean) {
    let a = 100;

    if (input) {
        // Still okay to reference 'a'
        let b = a + 1;
        return b;
    }

    // Error: 'b' doesn't exist here
    return b;
}
```

Aquí tenemos dos variables locales `a` y `b`. El ámbito de `a` se limita al cuerpo de `f`, y el de `b` al bloque de la instrucción `if` que la contiene.

Otra característica de las variables con ámbito de bloque es que no se pueden leer ni escribir antes de declararlas. Estas variables "existen" en todo su ámbito, pero todos los lugares hasta su declaración forman parte de su *temporal dead zone* (zona muerta temporal). Es solo una forma elegante de decir que no puedes acceder a ellas antes de la instrucción `let`, y por suerte TypeScript te avisa.

```typescript-ignore
a++; // illegal to use 'a' before it's declared;
let a;
```

## Volver a declarar

Con las declaraciones `var` da igual cuántas veces declares tus variables: siempre obtienes solo una:

```typescript-ignore
var x = 10;
var x = 20; 
```

En el ejemplo de arriba, todas las declaraciones de `x` se refieren en realidad a la *misma* `x`, y eso es totalmente válido. Esto provoca a menudo errores. Por suerte, las declaraciones `let` no son tan permisivas.

```typescript-ignore
let x = 10;
let x = 20; // error: can't re-declare 'x' in the same scope
```

## Ocultación (shadowing)

Crear un nombre nuevo en un ámbito más anidado se llama *shadowing* (ocultación). Es un arma de doble filo: ocultar sin querer puede causar errores, pero también puede evitar ciertos errores. Imagina, por ejemplo, una función `sumMatrix` que usa variables `let`.

```typescript
function sumMatrix(matrix: number[][]) {
    let sum = 0;
    for (let i = 0; i < matrix.length; i++) {
        var currentRow = matrix[i];
        for (let i = 0; i < currentRow.length; i++) {
            sum += currentRow[i];
        }
    }

    return sum;
}
```

Esta versión del bucle calcula bien la suma, porque la `i` del bucle interior oculta la `i` del bucle exterior. *Normalmente* conviene evitar la ocultación para escribir código más claro, por ejemplo así:

```typescript-ignore
function sumMatrix(matrix: number[][]) {
    let sum = 0;
    for (let i = 0; i < matrix.length; i++) {
        var currentRow = matrix[i];
        for (let j = 0; j < currentRow.length; j++) {
            sum += currentRow[j];
        }
    }

    return sum;
}
```

Hay situaciones en las que puede tener sentido aprovechar la ocultación, pero aquí deberías pensarlo bien.

# Declaraciones `const`

Las declaraciones `const` son otra forma de declarar variables.

```typescript
const numLivesForCat = 9;
```

Son como las declaraciones `let`, pero, como su nombre indica, su valor ya no se puede cambiar una vez asignado. Dicho de otro modo: tienen las mismas reglas de ámbito que `let`, pero no puedes asignarles un valor nuevo.
