# Tipos

Para que los programas sean útiles, tenemos que poder trabajar con algunas de las unidades de datos más sencillas: números, cadenas de texto, estructuras, valores booleanos y cosas parecidas.

## Inferencia de tipos

En TypeScript hay varios lugares donde se usa la inferencia de tipos para obtener información de tipo cuando no se indica un tipo de forma explícita. Por ejemplo, en este código

```typescript
let x = 3;
let y = x + 3
```

para la variable `x` se deduce el tipo `number`. Del mismo modo, para la variable `y` se deduce el tipo `number`. Este tipo de inferencia ocurre al inicializar variables y miembros, al fijar valores por defecto de parámetros y al determinar los tipos de retorno de las funciones.

Todos los ejemplos siguientes llevan una indicación de tipo como ejemplo, pero funcionan igual sin ella.

## Booleano

El tipo de datos más sencillo es el valor `true` o `false`, que se llama valor `boolean`.

```typescript
let isDone: boolean = false;
```

## Número

Se admiten tanto números enteros como números con decimales. A veces los números también se llaman *literales numéricos*.

### Enteros: números enteros

Los valores enteros se pueden escribir en notación decimal, hexadecimal, binaria y octal. Si el número no está escrito en forma decimal, unos caracteres especiales indican de qué forma se trata:

* Decimal: sin notación especial
* Hexadecimal: pon `0x` delante del valor
* Binario: pon `0b` delante del valor
* Octal: pon `0o` delante del valor

```typescript
let decimal: number = 42;
let hexadecimal: number = 0xf00d;
let binary: number = 0b1010;
let octal: number = 0o744;
```

### Números de coma flotante: números con decimales

Los números también pueden tener una parte fraccionaria. El punto decimal está entre las cifras del número. Pero los números de *coma flotante* pueden tener el punto decimal en cualquier lugar entre las cifras, como: 3.14159 o 651.75.

```typescript
let num = 0
num = 6.7
num = 10.083
```

## Cadena de texto #string

Como en otros lenguajes, usamos el tipo `string` para los datos de texto. Pon las cadenas entre comillas dobles (`"`) o simples (`'`).

```typescript
let myColor: string = "blue";
myColor = 'red';
```

También puedes usar *cadenas de plantilla*, que pueden ocupar varias líneas y contener expresiones incrustadas. Estas cadenas van entre comillas invertidas (`` ` ``), y las expresiones incrustadas tienen la forma `${ expr }`.

```typescript
let fullName: string = `Bob Bobbington`;
let age: number = 37;
let sentence: string = `Hello, my name is ${ fullName }.

I'll be ${ age + 1 } years old next month.`
```

Esto equivale a esta declaración de `sentence`:

```typescript
let fullName: string = `Bob Bobbington`;
let age: number = 37;
let sentence: string = "Hello, my name is " + fullName + ".\n\n" +
    "I'll be " + (age + 1) + " years old next month."
```

## Arreglo #array

Con los arreglos puedes trabajar con una serie ampliable de valores a los que accedes mediante un índice entero. Los tipos de arreglo se pueden escribir de dos formas. En la primera, indicas el tipo de los elementos seguido de `[]` para marcar un arreglo de ese tipo de elementos:

```typescript
let list: number[] = [1, 2, 3];
```

La segunda forma usa un tipo de arreglo genérico, `Array<elemType>`:

```typescript
let list: Array<number> = [1, 2, 3];
```

### ~hint

En la @boardname@, todos los elementos de un arreglo tienen que ser del mismo tipo.

### ~

## Enum

Un complemento útil a los tipos de datos estándar de JavaScript es el `enum`. Como en lenguajes como C#, un enum es una forma de dar nombres más amigables a conjuntos de valores numéricos.

```typescript
enum Color {Red, Green, Blue}
let c: Color = Color.Green;
```

Por defecto, la numeración de los miembros del enum empieza en `0`. Puedes cambiarlo fijando a mano el valor de un miembro. Por ejemplo, podemos hacer que el ejemplo anterior empiece en `1` en lugar de en `0`:

```typescript
enum Color {Red = 1, Green, Blue}
let c: Color = Color.Green;
```

O incluso fijar a mano todos los valores del enum:

```typescript
enum Color {Red = 1, Green = 2, Blue = 4}
let c: Color = Color.Green;
```

## Any

El tipo `any` de TypeScript no se admite en la @boardname@.

## Void

`void` significa que no hay ningún tipo. Lo verás a menudo como tipo de retorno de funciones que no devuelven ningún valor:

```typescript
function warnUser(): void {
    //...
}
warnUser();
```

Declarar variables de tipo `void` no tiene sentido.

## Null y undefined

Una variable no siempre tiene un valor. Si una variable tiene que existir pero no debe tener un valor de ningún tipo, se le puede poner nada, es decir, `null`. Esto suele ser útil para indicar que una variable no tiene significado en ese momento.

```typescript-ignore
if (encoder.active) {
    position = encoder.readPosition();
} else {
    position = null;
}
```

De forma parecida, `undefined` indica que una variable no tiene valor:

```typescript-ignore
let message: string = undefined;
let received = false;

while (!received) {
    message = ports.readString();
    if (message != undefined)
        received = true;
    } else {
        pause(1000);
    }
}
```
