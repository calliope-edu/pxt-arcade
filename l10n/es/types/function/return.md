# return

Devuelve un valor de resultado de una función al programa.

```sig
function doSomething(){
    return 0
}
doSomething()
```

Cuando has creado una función en tu programa, se puede usar como bloque en otras partes de tu programa. Si tu función debe producir un resultado que tu
programa pueda usar, puedes _devolver_ un valor desde la función. Esto se hace con una instrucción **return** dentro de la función.

Puedes asignar a una variable el valor de retorno de una función o usarlo en una
expresión, por ejemplo:

```blocks
let result = 0
function oneToTen() {
    return Math.randomRange(0, 10)
}

if (oneToTen() > 5) {
    result = oneToTen()
}
```

La instrucción return suele estar al final de la función. Pero puedes poner una
instrucción return en cualquier lugar de la función. La ejecución del código de la
función termina en cuanto llega a una instrucción return. Se considera buen
estilo de programación colocar la instrucción return, si puedes, al
final de la función.

## Ejemplo #example

Una función calcula el volumen de un cubo. El valor del resultado se devuelve al
programa.

```blocks
let side = 0;
let volume = 0;
function cubeit() {
    return side * side * side;
}

side = 15;
volume = cubeit();
side = 21;
volume = cubeit();
```

En el ejemplo, la función **cubeit** se llama dos veces para calcular el volumen de cubos de distintos tamaños. El código de la función se queda en un solo lugar. No hay que copiarlo en cada lugar del programa donde quieras calcular el volumen de un cubo. ¡Eso es muy práctico! Tu código se puede reutilizar.

## Véase también #seealso
 
[llamada](/types/function/call),
[definición](/types/function/define)
