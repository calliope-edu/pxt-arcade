# añadir al guion

Añade una frase a la lista de frases que el corgi puede decir.

```sig
corgio.create().addToScript("")
```

Al corgi se le "enseña" una frase nueva añadiéndola a su lista de frases conocidas.

## Parámetros

* **input**: un [texto](/types/string) con la nueva frase que se añade a la lista de frases conocidas.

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

[ladrar](/reference/corgio/bark)

```package
corgio
```