# Static TypeScript

### ~ hint

Esto es un borrador que describe el diseño de Static TypeScript (STS): no es exactamente lo que está implementado, pero se acerca bastante. Los comentarios son bienvenidos.

### ~

[TypeScript](http://typescriptlang.org) es un superconjunto tipado de JavaScript que permite a quienes programan en JavaScript aprovechar las ventajas del IntelliSense, la comprobación estática y la refactorización que hacen posibles los tipos. TypeScript tiene tipado gradual, es decir, los tipos son opcionales. La inferencia de tipos ayuda a asignar tipos al código sin tipos.

En este documento definimos un subconjunto de TypeScript llamado Static TypeScript (STS, para abreviar). Se creó para poder programar con un lenguaje de scripts computadoraes físicos basados en microcontroladores con poca memoria. El primer uso de Static TypeScript es la [micro:bit](http://microbit.org), que tiene 16 KB de RAM.

Lo mejor es imaginar STS como un subconjunto de TypeScript al estilo de C#/Java/C++, en el que todos los tipos se conocen en tiempo de compilación. Esto permite una conexión eficiente con un entorno de ejecución en C++ (en la micro:bit, la [Lancaster University micro:bit DAL](https://github.com/lancaster-university/microbit-dal)). STS intenta conservar todo lo posible el significado de JavaScript, en la medida en que lo permiten las limitaciones del tipado estático.

# Adiós a los tipos Any, Union e Intersection y a las partes malas

En TypeScript, el tipo *Any* es "el único tipo que puede representar cualquier valor de JavaScript sin restricciones". En TypeScript, cada expresión, cada valor y cada función de un programa tiene que tener un tipo, aunque quien programa no lo indique expresamente. Según la referencia del lenguaje TypeScript:

    "En los lugares donde no se indica ningún tipo de forma expresa y TypeScript no puede deducir uno, se supone el tipo Any."
    

STS no permite los tipos Any, Union ni Intersection. Como consecuencia, STS prohíbe programas en los que un elemento del programa pueda representar muchas clases de valores en tiempo de ejecución (por ejemplo, una variable que en un momento de la ejecución es una cadena y en otro un número, como indica el tipo Union *string | number*).

Por esta decisión, muchas funciones dinámicas de JavaScript (y por tanto de TypeScript) no están en STS: * la función *eval*; * la instrucción *with*; * el acceso a la propiedad prototype (adiós a la herencia basada en prototipos); * las propiedades calculadas; * el acceso al puntero "this" fuera de una clase; * la expresión typeof; * las aserciones de tipo

STS también excluye funciones que consideramos históricas, como la instrucción var y el bucle for-in (for-of sí se admite). Si crees que alguno de los elementos anteriores debería aparecer en un curso de introducción a la programación, dilo ahora o calla para siempre.

# ¡Hola, Static TypeScript!

STS incluye muchas de las partes buenas de TypeScript, entre ellas * código en el nivel superior de un archivo; el programa "Hola mundo" es de verdad una sola línea: `console.log("Hello world")` * declaraciones de variables con ámbito léxico con `let` y `const` * clases con campos estáticos y de instancia, métodos y constructores; propiedades tipo método (accesores get/set); la palabra clave `new`; * interfaces para describir la forma de datos (tipo registro) * definiciones de funciones anidadas (con ámbito léxico y recursión) y funciones flecha * clases, métodos y funciones genéricos para reutilizar código (ver limitaciones más abajo) * espacios de nombres (una forma de módulos) * instrucciones estándar de control de flujo * instrucciones `if ... else if ... else` * bucles: instrucciones `while`, `do ... while`, `for(;;)` y `for ... of` * instrucciones `break`/`continue`; también con bucles con nombre * la instrucción `switch` * expresiones booleanas y aritméticas estándar * el operador condicional `?` y operadores booleanos con evaluación perezosa * todos los operadores aritméticos (incluidos los operadores bit a bit); * literales * literales primitivos * literales de arreglo `[1, 2, 3]` * literales de objeto `{ foo: 1, bar: "two" }` * plantillas de cadena (`` `x is ${x}` ``)

Los elementos de TypeScript que no se han nombrado en las secciones anteriores como parte de STS quedan excluidos de STS por ahora (encontrarás una lista de estos elementos en una sección posterior). Si nos hemos dejado algo que claramente debería estar en STS, ¡avísanos!

# Comprobación de tipos en STS

El sistema de tipos de TypeScript es muy amplio y tiene un concepto complejo de compatibilidad y sustituibilidad de tipos. STS conserva muchas de las reglas de comprobación de tipos de TypeScript (por ejemplo, el subtipado estructural), pero cambia el concepto de compatibilidad/sustituibilidad de tipos para reducir los errores en tiempo de ejecución. Nuestro objetivo es encontrar todos los errores posibles ya en tiempo de compilación y, aun así, mantener un lenguaje expresivo con arreglos, funciones, clases y genéricos. Por eso prohibimos, por ejemplo, las conversiones descendentes (downcasts) explícitas o implícitas y la bivarianza en el subtipado de funciones.

## Tipos primitivos

STS separa los tipos primitivos (sin caja) *number*, *enum* y *boolean* de los tipos por referencia (con caja), como las cadenas y los objetos. Esto significa que un código como:

```typescript
let a: Object = 3
```

no está permitido en STS, porque los tipos primitivos no son objetos (aunque los tipos primitivos admiten métodos básicos como `toString`).

En una diferencia importante con JavaScript, STS trata los *números* como enteros de 32 bits en lugar de como doubles (como en JavaScript). STS todavía no admite números de coma flotante.

### ~ hint

TODO: no permitir conversiones implícitas entre tipos primitivos ni entre tipos primitivos y de objeto. Ahora mismo permitimos

```typeScript
let x : number = null
basic.showNumber(x)
let y : number = undefined
basic.showNumber(y)
let s: string = null
basic.showString(s)
```

donde null y undefined se convierten en el número 0. Para los números está bien, pero para las cadenas es bastante raro.

### ~

## Undefined, null y valores por defecto

Static TypeScript ofrece valores por defecto para XYZ. Undefined y null se tratan igual.

## Tipos de objeto

En TypeScript, las referencias a tipos de clase e interfaz, los tipos de arreglo, los tipos de tupla y los tipos de función se clasifican todos como *tipos de objeto*, que se relacionan entre sí mediante subtipado estructural.

En STS, las clases, los registros (descritos mediante interfaces), los arreglos, las tuplas y las funciones son *tipos separados* con las siguientes relaciones de tipos, que son un subconjunto propio de las relaciones de tipos de TypeScript.

### Clases

En STS, las clases y los registros se relacionan, como en TypeScript, mediante subtipado estructural, con estas restricciones adicionales: * las clases se pueden tratar como registros (mediante una conversión de clase a interfaz); * los registros no se pueden tratar como clases (no se permiten conversiones de interfaces a clases); * las conversiones entre clases solo son posibles de subclase a superclase, según la (clausura transitiva de la) cláusula *extends*: tipado nominal para clases; * las interfaces no pueden extender clases * una interfaz no puede tener el mismo nombre que una clase

El tratamiento de las clases en STS sigue un tipado nominal: se espera que un objeto de un tipo de clase tenga la implementación que pertenece a esa clase. Con un subtipado puramente estructural, se puede definir un objeto y luego convertirlo a un tipo de clase, aunque la implementación del objeto no tenga nada que ver con la implementación de la clase.

### Funciones

En STS, las funciones y los métodos se relacionan mediante el subtipado clásico de funciones (sin bivarianza de parámetros como en TypeScript). Además: * no se permite sobrecargar funciones/métodos; * una función solo se puede convertir en una interfaz J que tenga una única firma de llamada que encaje con el tipo de la función; la interfaz J no puede tener más propiedades

### Arreglos

Igual que las funciones, los arreglos solo se pueden convertir en una interfaz J que tenga una única firma de índice que encaje con el tipo del arreglo; la interfaz J no puede tener más propiedades.

## Propiedades opcionales

Las interfaces admiten propiedades opcionales. Lo siguiente es TypeScript válido

    interface Foo {
       a: number;
       b?: string;
    }
    
    let f: Foo = { a:42 }
    

En TypeScript/JavaScript, el objeto al que apunta f no tiene ninguna propiedad llamada `b`.

## Genéricos

Como desaparece el tipo Any, es muy importante admitir genéricos para poder reutilizar código con muchos tipos. STS admite funciones y clases genéricas con estas restricciones: * las funciones genéricas no se pueden usar como valores; * las funciones anidadas no pueden ser genéricas;

### ~ hint

TODO * La comprobación de tipos de los genéricos debería seguir a Java (que usa borrado de tipos, type erasure).

### ~

## Void y Never

TODO (no mucho)

# Compilación de STS

# TODO

[¡¡¡Todavía hay que tratar las excepciones, las expresiones regulares, la depuración y async!!!]
