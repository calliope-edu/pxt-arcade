# Al iniciar

Un evento que se ejecuta cuando empieza el programa.

```blocks
let thousand = 1000
```

`al iniciar` es un evento especial que se ejecuta al empezar el programa, antes que todos los demás eventos. Usa este evento para preparar (inicializar) el programa.

## #exstart

## ¿Y en JavaScript?

¿Dónde está `al iniciar`...?

```typescript
function onStart(){} // No existo
```

`al iniciar` existe **solo** en el editor de bloques. En JavaScript, todo el código se ejecuta en orden a partir de la primera línea.

## ¡Eh, mis eventos se han movido! #eventsmoved

Cuando convertimos los bloques en JavaScript, siempre colocamos todos los registros de eventos (botones, agitar, ...) antes de ejecutar el código de `al iniciar`.

Si un bloque de `al iniciar` hace una pausa, los demás eventos registrados también tienen la oportunidad de ejecutarse.

## #eventorder

## #examples
