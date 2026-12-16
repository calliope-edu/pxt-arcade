# al actualizar el juego cada

Ejecuta código cada vez que pasa un intervalo de tiempo.

```sig
game.onUpdateInterval(500, function () {
	
})
```

Hay eventos con los que puedes ejecutar código cuando los objetos se superponen, chocan, se crean o se destruyen. Con los eventos también puedes reaccionar cuando se pulsan botones o cuando los contadores del juego llegan a cero. Pero si quieres código que controle con regularidad lo que pasa en el juego, tienes que ejecutarlo en una función de actualización.

Tu programa trabaja junto con el motor del juego mediante una función de actualización. El motor del juego llama a la función de actualización en un intervalo de tiempo que tú eliges. En la función de actualización puedes escribir código que compruebe las posiciones de los objetos o las condiciones que cambian la puntuación, que ajuste el número de vidas o que compruebe si ha pasado algo que termina el juego.

Con **onUpdateInterval** decides cada cuánto se ejecuta tu código de actualización. Esto es distinto de [onUpdate](/reference/game/on-update), donde el motor del juego decide cuándo se ejecuta tu código de actualización.

Si tu programa tiene funciones [onUpdate](/reference/game/on-update) y también **onUpdateInterval**, el código de tu función **onUpdateInterval** se ejecuta primero.

# Parámetros

* **period** un [número](/types/number) de milisegundos que se espera antes de ejecutar el código del intervalo. 
* **a**: el código que se ejecuta cuando ha pasado el tiempo de **period**

## Ejemplo #example

Comprueba cada segundo si quedan vidas. Si no quedan, ¡termina el juego!

```blocks
game.onUpdateInterval(1000, function () {
	if (info.life() < 1) {
        game.gameOver(false)
    }
})
```

## Véase también #seealso

[al actualizar el juego](/reference/game/on-update)