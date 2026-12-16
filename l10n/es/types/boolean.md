# Booleano

Algo que solo es verdadero o falso.

Un valor booleano tiene uno de dos valores posibles: `true` (verdadero) o `false` (falso). Los operadores booleanos (lógicos) (*y*, *o*, *no*) toman entradas booleanas y producen con ellas un nuevo valor booleano. Las comparaciones de otros tipos ([números](/types/number), [cadenas](/types/string)) con operadores lógicos producen valores booleanos.

Estos bloques representan los valores booleanos `true` y `false`. Puedes usarlos en cualquier lugar donde se espere un valor booleano:

```blocks
let on = true;
let off = false;
off = false;
```

Puedes fijar y comparar otros valores booleanos:

```blocks
let on = true;
let off = !on;
let switcher = on;
let lights = off;

if (switcher) {
    lights = on;
} else {
    lights = off;
}
```

Comparar otros tipos:

```blocks
let cool = 50;
let temp = 65;
let warming = temp > cool;

if (warming) {
    let message = "It's warming up."
}
```

### Véase también

[Booleano (bloques)](/blocks/logic/boolean)
