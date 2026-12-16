# registrar

Escribe una línea de texto en la salida de la consola.

```sig
console.log("");
```

Una línea de texto es una cadena de texto a la que se añaden al final dos caracteres especiales: _retorno de carro_
y _salto de línea_. En realidad, estos caracteres son solo códigos que significan: empieza una línea nueva.
A veces aparecen en el código como ``"\r\n"``.

Después de ``||console:consola registrar||``, cada texto nuevo en la salida de la consola empieza en una línea nueva.

Con ``||console:consola registrar||``, los caracteres de salto de línea se añaden automáticamente. Solo tienes que indicar el texto que quieres escribir.

## Parámetros

* **text**: la [cadena de texto](/types/string) que se escribe en la salida de la consola.

## Ejemplo #example

Escribe dos mensajes de saludo en la salida de la consola.

```blocks
console.log("How are you today?");
pause(5000);
console.log("Well that's great! I'm doing well too.");
```

## Véase también #seealso

[registrar valor](/reference/console/log-value)