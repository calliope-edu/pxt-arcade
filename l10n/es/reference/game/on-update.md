# al actualizar el juego

Ejecuta código para actualizar el juego.

```sig
game.onUpdate(function () {
	
})
```

Hay eventos con los que puedes ejecutar código cuando los objetos se superponen, chocan, se crean o se destruyen. Con los eventos también puedes reaccionar cuando se pulsan botones o cuando los contadores del juego llegan a cero. Pero si quieres código que controle con regularidad lo que pasa en el juego, tienes que ejecutarlo en una función de actualización.

Tu programa trabaja junto con el motor del juego mediante una función de actualización. El motor del juego llama a la función de actualización a intervalos regulares. En la función de actualización puedes escribir código que compruebe las posiciones de los objetos o las condiciones que cambian la puntuación, que ajuste el número de vidas o que compruebe si ha pasado algo que termina el juego.

## El bucle del juego

Una parte fundamental de la programación de juegos es el bucle del juego (game loop). Forma parte del motor del juego de @boardname@. Un bucle del juego mantiene en marcha todo lo que pasa en el juego. Como código sencillo, podría ser así:

```typescript-ignore
while (!gameOver) {
    checkInputs()
    gameUpdate()
    showGameUpdates()
}
```

Como parte de **gameUpdate**, se ejecuta el código de tu **onUpdate** para hacer las actualizaciones regulares de tu juego. El tiempo entre actualizaciones (frecuencia de actualización) lo decide el motor del juego. Este intervalo es lo bastante corto como para que nadie tenga que esperar a que tu programa haga sus actualizaciones. En un **onUpdate** va el código que debe ejecutarse con regularidad, pero que no depende de un intervalo de tiempo fijo. Si quieres que tu código de actualización se ejecute en un intervalo de tiempo que elijas tú, usa [onUpdateInterval](/reference/game/on-update-interval).

## Parámetros

* **a**: el código que mueve o cambia los objetos.

## Ejemplo #example

Crea un objeto y ponlo en movimiento. En la función **onUpdate**, comprueba si el objeto llega al borde de la pantalla. Si es así, envíalo en la dirección contraria.

```blocks
let miSprite: Sprite = null
miSprite = sprites.create(img`
. . . . . 5 5 5 5 5 5 . . . . . 
. . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
. . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
. . . . . 5 5 5 5 5 5 . . . . . 
`, SpriteKind.Player)
miSprite.vx = 30
game.onUpdate(function () {
    if (miSprite.x > scene.screenWidth()) {
        miSprite.vx = -30
    } else if (miSprite.x < 0) {
        miSprite.vx = 30
    }
})
```

## Véase también #seealso

[al actualizar el juego cada](/reference/game/on-update-interval)
