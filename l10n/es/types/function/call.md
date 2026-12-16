# Llamada a función

Usa una función en cualquier lugar de un programa mediante su nombre.

```sig
function doSomething(){}
doSomething();
```

Cuando has creado una función en tu programa, se puede usar como bloque en otras partes de tu programa. Para
usar tu función, haces una _llamada a función_. Es como si llamaras a un amigo para pedirle ayuda. La función contiene
código que hace algo para ayudar al resto de tu código. Así que _llamas_ a tu función para pedirle ayuda y que
haga algo ahora mismo. Por ejemplo, así:

```blocks
let side = 0;
let volume = 0;
function cubeit() {
    volume = side * side * side;
}

side = 15;
cubeit();
side = 21;
cubeit();
```

En el ejemplo, la función **cubeit** se llama dos veces para calcular el volumen de cubos de distintos tamaños. El código de la función se queda en un solo lugar. No hay que copiarlo en cada lugar del programa donde quieras calcular el volumen de un cubo. ¡Eso es muy práctico! Tu código se puede reutilizar.

## Véase también #seealso
 
[definición](/types/function/define),
[return](/types/function/return)
