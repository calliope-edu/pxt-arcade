# comparar

Compara dos cadenas según el orden de sus caracteres.

```sig
"".compare("");
```

Dos cadenas se comparan según el orden de sus caracteres. Si una cadena `A` tiene `"111"`, es menor que una cadena con `"512"`. Una cadena con `"Algo"` es menor que `"Nada"`, porque `'N'` va después de `'A'` en el abecedario.

La cadena `"abcdefg"` es mayor que `"abcdefa"`. Las dos son casi iguales, pero se diferencian en el último carácter: el de la segunda cadena es menor que el de la primera. Por eso, al compararlas, toda la cadena es menor. En bloques, la comparación de estas cadenas se ve así:

```block
let iamGreater = false;
if ("abcdefg".compare("abcdefa") > 0) {
    iamGreater = true;
}
```

## Parámetros

* **that**: la [cadena](/types/string) que se compara con esta cadena.

## Devuelve

* un [número](/types/number) que es -1, 0 o 1. Estos números significan lo siguiente:

> **-1**: esta cadena es menor que la cadena con la que se compara.  
> **0**: esta cadena es igual que la cadena con la que se compara.  
> **1**: esta cadena es mayor que la cadena con la que se compara.

## Ejemplos #exsection

### Qué ave es un pato #ex1

Descubre qué ave es un `"Pato"`.

```blocks
let match = false;
let bird = "Pato";
if (bird.compare("Cuervo") == 0) {
    match = true;
} else if (bird.compare("Ganso") == 0) {
    match = true;
} else if (bird.compare("Pato") == 0) {
    match = true;
}
```

### Compara las aves #ex2

Descubre cómo se comparan otras aves con el `"Pato"`.

```blocks
let pajaros= ["Cuervo", "PATO", "Ganso", "Pato", "Aguila", "Aguila pescadora"];
let menosPajaros = 0;
let masPajaros = 0;
let patos = 0;

for (let pajaro of pajaros) {
    let result = pajaro.compare("Pato");
    if (result < 0) {
        menosPajaros++;
    } else if (result > 0) {
        masPajaros++;
    } else {
        patos++;
    }
}
```