# arcade-sprite-data

## Uso

Esta extensión añade bloques para guardar y leer datos
en objetos. Los bloques aparecen abajo del todo en la categoría **Objetos**.

* Guardar números

```blocks
let miSprite = sprites.create(sprites.food.smallApple, SpriteKind.Player)
sprites.setDataNumber(miSprite, "life", 3)
sprites.changeDataNumberBy(miSprite, "life", -1)
let life = sprites.readDataNumber(miSprite, "life")
```

* Guardar cadenas de texto

```blocks
let miSprite = sprites.create(sprites.food.smallApple, SpriteKind.Player)
sprites.setDataString(miSprite, "name", "alex")
let name = sprites.readDataString(miSprite, "name")
```

* Guardar valores booleanos

```blocks
let miSprite = sprites.create(sprites.food.smallApple, SpriteKind.Player)
sprites.setDataBoolean(miSprite, "sleepy", false)
let sleepy = sprites.readDataBoolean(miSprite, "sleepy")
```

* Guardar objetos

```blocks
let alex = sprites.create(sprites.duck.duck1, SpriteKind.Player)
let steve = sprites.create(sprites.food.smallBurger, SpriteKind.Food)
sprites.setDataSprite(steve, "other", alex)
```
* Guardar imágenes

```blocks
let miSprite = sprites.create(sprites.food.smallApple, SpriteKind.Player)
sprites.setDataImage(miSprite, "flipped", sprites.vehicle.carBlueBack)
let altImage = sprites.readDataImage(miSprite, "flipped")
```

Fuente: [microsoft/arcade-sprite-data](https://github.com/microsoft/arcade-sprite-data/tree/v0.2.1) (v0.2.1)

```package
arcade-sprite-data
```
