# ladrar

Haz que el corgi diga una frase de la lista de frases conocidas.

```sig
corgio.create().bark()
```

Al corgi se le "enseñan" frases nuevas con el bloque [enseñar](/reference/corgio/add-to-script). La frase que dice se elige al azar.

## Ejemplo #example

Enseña al corgi algunas frases nuevas. Haz que el corgi diga una frase cada `2` segundos.

```blocks
let myCorg = corgio.create(SpriteKind.Player)
myCorg.verticalMovement(true)
myCorg.horizontalMovement(true)
myCorg.addToScript("bark")
myCorg.addToScript("ruff, ruff")
myCorg.addToScript("ooow, ooow")
myCorg.addToScript("yip, yip")
game.onUpdateInterval(2000, function () {
    myCorg.bark()
})
```

## Véase también #seealso

[añadir al guion](/reference/corgio/add-to-script)

```package
corgio
```