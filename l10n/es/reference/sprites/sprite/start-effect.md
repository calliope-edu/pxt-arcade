# empezar efecto

Empieza un efecto integrado en un objeto.

```sig
sprites.create(null).startEffect(effects.spray, 500)
```

Hay varios efectos de movimiento de partículas integrados que puedes añadir a un objeto. En el editor de bloques, eliges el efecto de la lista del bloque. En JavaScript, eliges uno de los efectos del espacio de nombres ``effects``. El efecto dura para siempre, a no ser que indiques un valor para la duración (``duration``). Puedes detener el efecto con la función [clearParticles](/reference/sprites/sprite/clear-particles).

## Parámetros

* **effect**: el efecto que quieres empezar en el objeto.
* **duration**: un [número](/types/number) opcional que indica cuánto tiempo debe durar el efecto, en milisegundos. Si no indicas ningún valor para la duración, el efecto sigue funcionando.

## Ejemplo #example

Empieza un efecto de rociado ``cool radial`` de 5 segundos en el objeto mancha.

```blocks
let blobject: Sprite = null
blobject = sprites.create(img`
    . a a a a .
    . a a a a .
    a a a a a a
    a a a a a a
    . a a a a .
    . a a a a .
`, 0)
blobject.startEffect(effects.coolRadial, 5000)
```

## Véase también #seealso

[eliminar efectos](/reference/sprites/sprite/clear-particles)
