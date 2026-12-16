# Booleano

Un valor booleano tiene uno de dos valores posibles: `true` (verdadero) o `false` (falso). Los operadores booleanos (lógicos) (*y*, *o*, *no*) combinan valores booleanos y dan un nuevo valor booleano. Los operadores de comparación sobre otros tipos ([números](/types/number), [cadenas de texto](/types/string)) dan un valor booleano.

Estos bloques representan los valores booleanos `true` y `false`, que puedes poner en cualquier sitio donde se espere un valor booleano:

```block
let on = true;
```

Los tres bloques siguientes representan los tres operadores booleanos (lógicos):

```block
let and = true && false;
let or = true || false;
let not = !true;
```

Los seis bloques siguientes representan operadores de comparación que dan un valor booleano. La mayoría de las comparaciones que harás serán con [números](/types/number):

```block
let equality = 42 == 42;
let inequality = 42 != 42;
let lowerThan = 42 < 0;
let greaterThan = 42 > 0;
let lowerOrEqualThan =42 <= 0;
let greaterOrEqualThan = 42 >= 0;
```

Los valores y operadores booleanos se usan a menudo con una instrucción [si](/blocks/logic/if) o [mientras](/blocks/loops/while) para decidir qué código se ejecuta a continuación. Por ejemplo:

```block
let a = 5
let b = 87

if (a < b) {
    a += 1
}

while (a < b) {
    a += 1
}
```

## Funciones que devuelven un valor booleano

Algunas funciones devuelven un valor booleano que puedes guardar en una variable booleana. Por ejemplo, el código siguiente obtiene el estado encendido/apagado de `point (1, 2)` y lo guarda en la variable booleana `on`. Después, el código borra la pantalla si `on` es `true`:

## Operaciones booleanas

Los operadores booleanos reciben valores booleanos y calculan con ellos un resultado booleano:

## Conjunción: `A y B`

`A y B` da `true` si y solo si tanto A como B son true:

```block
let off = false && false;
let off2 = false && true;
let off3 = true && false;
let on = true && true;
```

## Disyunción: `A o B`

`A o B` da `true` si `A` o `B` es true, o si tanto `A` como `B` son true:

```block
let off = false || false;
let on = false || true;
let on2 = true || false;
let on3 = true || true;
```

## Negación: `no A`

`no A` da lo contrario (la negación) de A:

```block
let on = !false;
let off = !true;
```

## #examples
