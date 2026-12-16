# Si...

Ejecuta código según si una condición [booleana](/blocks/logic/boolean) es verdadera (true) o falsa (false).

```block
if(true) {
}
```

El código dentro del bloque **`si`** solo se ejecuta si el bloque de condición es **verdadero (true)**. Para una condición **true** puedes comparar variables con valores o variables con variables.

```block
let reward = false;
let perfect = 0;
let myScore = 0;
if (myScore < 10) {
    myScore += 1;
}

if (myScore == perfect) {
    reward = true;
}
```

## Condición contraria: `si no` #oppositecondition

Si quieres que se ejecute otro código cuando la condición contraria es **true**, ponlo en una zona adicional del bloque llamada **`si no`**.

```block
let colorMix = 0;
let favColor = "orange";

if (favColor == "blue")
{
    colorMix = 7;
} else {
    colorMix = 472;
}
```

## Condición contraria, pero comprobando algo más: `si no, si...`

Otra acción condicional sería añadir un **`si...`** a un **`entonces...`** para formar un **`si no, si...`**. Funciona así:

```block
let reward = false;
let nearPerfect = 0
let perfect = 0
let myScore = 0;
if (myScore < 10) {
    myScore += 1;
}

if (myScore == perfect) {
    reward = true;
} else if (myScore == nearPerfect) {
    reward = true;
}
```

Seguramente adivinas que una forma más larga de decir lo mismo es esta:

```block
let reward = false;
let nearPerfect = 0;
let perfect = 0;
let myScore = 0;
if (myScore < 10) {
    myScore += 1;
}

if (myScore == perfect) {
    reward = true;
} else {
    if (myScore == nearPerfect) {
        reward = true;
    }
}
```

## ~hint

Al hacer clic en el símbolo de más **(+)** se añaden secciones *si no* o *si no, si...* al bloque *si...* actual.

## ~

## #examples
