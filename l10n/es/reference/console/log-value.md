# registrar valor

Escribe un par **nombre:valor** como línea de texto en la salida de la consola.

```sig
console.logValue("x", 0);
```

Un par **nombre:valor** es una cadena de texto que contiene tanto un nombre para un valor
como el propio valor. Si envías un valor de temperatura de 32 grados como par _nombre:valor_,
aparece así en la salida de la consola: "temperature:32". Así puedes relacionar bien un valor numérico
con su significado.

``||console:registrar valor||`` hace justo eso: indicas el nombre y el valor como dos partes y el bloque
los envía como un par.

## Parámetros

* **name**: una [cadena de texto](/types/string) que forma la parte del nombre del par _nombre:valor_
* **value**: un [número](/types/number) que forma la parte del valor del par _nombre:valor_

## Ejemplo #example

Envía pares _nombre:valor_ para números impares y pares a la salida de la consola.

```blocks
for (let i = 0; i < 10; i++) {
    if (i % 2 > 0) {
        console.logValue("odd", i)
    } else {
        console.logValue("even", i)
    }
}
```

## Véase también #seealso

[registrar](/reference/console/log)