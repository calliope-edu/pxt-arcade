# Tres en raya – Parte 3

## 👀 Echa un vistazo a tu código

- :computer: En el 1.er tutorial construimos nuestro tablero como **mapa de teselas** y lo llenamos de 💎 **símbolos aleatorios**.

- :computer: En el 2.º tutorial hicimos que pudieras 🕹️ **mover el cursor** y creamos una función que 🔎 **encuentra y elimina** filas de tres teselas iguales.

- :computer: En este último tutorial programaremos cómo se ↔️ **intercambian** las teselas del cursor.

El código de las actividades anteriores ya está en el área de trabajo.

Tómate un momento para ver qué hace este código antes de pasar al siguiente paso.

Si tu código no funciona, puedes elegir **Reemplazar mi código** abajo para usar un código inicial.

## Intercambiar con el botón A

Llega la última parte de nuestro juego: ¡el botón A tiene que intercambiar teselas!

---

- :game: Desde ``||controller:Controles||``, arrastra un bloque ``||controller:cuando botón A presionado||`` a una zona libre del área de trabajo.

```blockconfig.local
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
	
})
```

```blocks
// @highlight
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
	
})
```

## Crear variables para el intercambio

Necesitamos algunas 🔤 variables para recordar las teselas que vamos a intercambiar.

---

- :variables: En la categoría ``||variables:Variables||`` de la caja de herramientas, usa el botón **Crear una variable...** para crear 3 variables llamadas **locationRight**, **locationLeft** y **swapImage**.

``||variables(noclick):locationRight||``: guarda la tesela derecha del cursor<br/>
``||variables(noclick):locationLeft||``: guarda la tesela izquierda del cursor<br/>
``||variables(noclick):swapImage||``: es un almacén temporal para intercambiar las imágenes de las teselas

- :variables: Ahora, desde la categoría ``||variables:Variables||`` de la caja de herramientas, arrastra tres bloques ``||variables:fijar||`` dentro del bloque ``||controller(noclick):cuando botón A presionado||`` y elige como nombres de variable **locationRight**, **locationLeft** y **swapImage**

```blocks
let locationRight: tiles.Location = null
let locationLeft: tiles.Location = null
let swapImage: Image = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    locationRight = 0
    locationLeft = 0
    swapImage = 0
})
```

## Obtener la posición de la 👉 tesela derecha del cursor

La tesela que está debajo del centro de un objeto cuenta como su 📍 posición en el mapa de teselas. Por cómo está colocado el cursor, esa posición cae en la tesela derecha.

---

- :tree: Desde ``||scene:Escenario||``, arrastra el bloque ``||scene:posición de cursor||`` dentro del bloque ``||variables(noclick):fijar locationRight||`` para sustituir el **0**

```blockconfig.local
let cursor: Sprite = null
cursor.tilemapLocation()
```

```blocks
let cursor: Sprite = null
let locationRight: tiles.Location = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    // @highlight
    locationRight = cursor.tilemapLocation()
    locationLeft = 0
    swapImage = 0
})
```

## Obtener la posición de la 👈 tesela izquierda del cursor

Ahora buscamos la tesela del lado izquierdo del cursor.

---

- :tree: Desde ``||scene:Escenario||``, arrastra el bloque ``||scene:posición izquierda de locationRight||`` dentro del bloque ``||variables(noclick):fijar locationLeft||`` para sustituir el **0**

¡Así obtienes la posición de una tesela más a la izquierda!

```blockconfig.local
let locationRight: tiles.Location = null
locationRight.getNeighboringLocation(CollisionDirection.Left)
```

```blocks
let cursor: Sprite = null
let locationRight: tiles.Location = null
let locationLeft: tiles.Location = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    locationRight = cursor.tilemapLocation()
    // @highlight
    locationLeft = locationRight.getNeighboringLocation(CollisionDirection.Left)
    swapImage = 0
})
```

## Guardar la imagen de la tesela derecha

Ya conocemos las posiciones de las teselas derecha e izquierda del cursor. Antes de intercambiarlas, tenemos que guardar temporalmente una de las 🖼️ imágenes de tesela.

---

- :tree: Desde la categoría ``||scene:Escenario||`` de la caja de herramientas, arrastra un bloque ``||scene:imagen de tesela en locationRight||`` dentro del bloque ``||variables(noclick):swapImage||`` para sustituir el **0**

```blockconfig.local
tiles.tileImageAtLocation(locationRight)
```

```blocks
let cursor: Sprite = null
let locationRight: tiles.Location = null
let locationLeft: tiles.Location = null
let swapImage: Image = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    locationRight = cursor.tilemapLocation()
    locationLeft = locationRight.getNeighboringLocation(CollisionDirection.Left)
    // @highlight
    swapImage = tiles.tileImageAtLocation(locationRight)
})
```

## ¡A intercambiar!

¡Ahora sí que ↔️ intercambiamos las dos teselas!

---

- :tree: Desde ``||scene:Escenario||``, arrastra el bloque ``||scene:fijar imagen de tesela en locationLeft a locationRight||`` y colócalo al final del bloque ``||controller(noclick):cuando botón A presionado||``

¡Así la imagen de la tesela izquierda pasa a la posición de la tesela derecha!

```blockconfig.local
let locationRight: tiles.Location = null
let locationLeft: tiles.Location = null
tiles.setTileAt(locationRight, tiles.tileImageAtLocation(locationLeft))
```

```blocks
let cursor: Sprite = null
let locationRight: tiles.Location = null
let locationLeft: tiles.Location = null
let swapImage: Image = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    locationRight = cursor.tilemapLocation()
    locationLeft = locationRight.getNeighboringLocation(CollisionDirection.Left)
    swapImage = tiles.tileImageAtLocation(locationRight)
    // @highlight
    tiles.setTileAt(locationRight, tiles.tileImageAtLocation(locationLeft))
})
```

## Terminar el intercambio

¡Ahora tenemos que poner la 🖼️ imagen guardada de la tesela derecha en la posición 👈 izquierda!

---

- :tree: Desde ``||scene:Escenario||``, arrastra el bloque ``||scene:fijar swapImage a locationLeft||`` y colócalo al final del bloque ``||controller(noclick):cuando botón A presionado||``

¡Ya han cambiado de sitio las dos teselas!

```blockconfig.local
let locationLeft: tiles.Location = null
let swapImage: Image = null
tiles.setTileAt(locationLeft, swapImage)
```

```blocks
let cursor: Sprite = null
let locationRight: tiles.Location = null
let locationLeft: tiles.Location = null
let swapImage: Image = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    locationRight = cursor.tilemapLocation()
    locationLeft = locationRight.getNeighboringLocation(CollisionDirection.Left)
    swapImage = tiles.tileImageAtLocation(locationRight)
    tiles.setTileAt(locationRight, tiles.tileImageAtLocation(locationLeft))
    // @highlight
    tiles.setTileAt(locationLeft, swapImage)
})
```

## ✅ Buscar filas después de intercambiar

Después de cada intercambio, llamamos aquí a nuestra función **clearMatches** para comprobar si se han formado filas en el tablero.

---

- :function: Desde ``||functions:Funciones||``, arrastra un bloque ``||functions:llamar clearMatches||`` al final del evento ``||controller(noclick):cuando botón A presionado||``

```blocks
// @hide
function clearMatches () {}
let cursor: Sprite = null
let locationRight: tiles.Location = null
let locationLeft: tiles.Location = null
let swapImage: Image = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    locationRight = cursor.tilemapLocation()
    locationLeft = locationRight.getNeighboringLocation(CollisionDirection.Left)
    swapImage = tiles.tileImageAtLocation(locationRight)
    tiles.setTileAt(locationRight, tiles.tileImageAtLocation(locationLeft))
    tiles.setTileAt(locationLeft, swapImage)
    // @highlight
    clearMatches()
})
```

## 🎉 ¡Enhorabuena!

¡Has creado un juego de puzle "Tres en raya"! 🟡🟢🟣  
Tómate tu tiempo para jugar. ¿Cuál es la puntaje más alta que consigues?

---

**Cómo se juega:**
- ➡️ Mueve tu cursor por la cuadrícula con las **flechas** o el **joystick**
- 🟢 Pulsa **A** para intercambiar las teselas que hay bajo el cursor
- 3️⃣ Forma filas de 3 o más símbolos iguales (en horizontal o en vertical)
- ❌ Si tu intercambio no forma ninguna fila, el juego termina

## Sigue adelante

Piensa cómo podrías llevar tu juego al siguiente nivel.

---

**Ideas de retos:**
- ⏱️ Añade una cuenta regresiva para darle más emoción
- 🔊 Añade música de fondo al juego
- 💎 Añade gemas especiales de potenciador que den más puntos
- 💥 Añade una reacción en cadena cuando las teselas nuevas formen filas
- 🔄 Permite girar el cursor e intercambiar en vertical
- 🎞️ Añade animaciones
- ❤️ Permite un número determinado de intercambios sin formar fila

Haz clic en **Listo** para volver al mapa de habilidades. ¡Consigue tu insignia y comparte tu juego con los demás!

```template
let cleared = false
let symbols: Image[] = []
let cursor: Sprite = null
scene.setBackgroundColor(13)
cursor = sprites.create(img`
    ffffffffffffffffffffffffffffffff
    ffffffffffffffffffffffffffffffff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ff............................ff
    ffffffffffffffffffffffffffffffff
    ffffffffffffffffffffffffffffffff
    `, SpriteKind.Player)
cursor.setPosition(80, 56)
tiles.setCurrentTilemap(tilemap`level1`)
symbols = [
assets.tile`Gem1`,
assets.tile`Gem2`,
assets.tile`Gem3`,
assets.tile`Gem4`,
assets.tile`Gem5`,
assets.tile`Gem6`
]
fillEmptyTiles()
info.setScore(0)
function fillEmptyTiles () {
    for (let emptyTile of tiles.getTilesByType(assets.tile`transparency16`)) {
        tiles.setTileAt(emptyTile, symbols._pickRandom())
    }
}
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.y += -16
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.y += 16
})
controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.x += -16
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.x += 16
})
function clearMatches () {
    cleared = false
    for (let gem of symbols) {
        for (let location of tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)) {
            let myTilemap = 0
            tileScanner.setTileAtLocations(location, assets.tile`transparency16`)
            cursor.startEffect(effects.confetti, 500)
            music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
            cleared = true
            info.changeScoreBy(1)
        }
    }
    fillEmptyTiles()
    if (!(cleared)) {
        game.gameOver(false)
    }
}
```

```blockconfig.global
function clearMatches () {}
function fillEmptyTiles () {}
cursor.startEffect(effects.confetti, 500)
music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
```

```package
tileScanner=github:riknoll/arcade-tile-scanner
```

```assetjson
{
  "README.md": " \n\n\n> Open this page at [https://jaqster.github.io/gems/](https://jaqster.github.io/gems/)\n\n## Use as Extension\n\nThis repository can be added as an **extension** in MakeCode.\n\n* open [https://arcade.makecode.com/](https://arcade.makecode.com/)\n* click on **New Project**\n* click on **Extensions** under the gearwheel menu\n* search for **https://github.com/jaqster/gems** and import\n\n## Edit this project\n\nTo edit this repository in MakeCode.\n\n* open [https://arcade.makecode.com/](https://arcade.makecode.com/)\n* click on **Import** then click on **Import URL**\n* paste **https://github.com/jaqster/gems** and click import\n\n#### Metadata (used for search, rendering)\n\n* for PXT/arcade\n<script src=\"https://makecode.com/gh-pages-embed.js\"></script><script>makeCodeRender(\"{{ site.makecode.home_url }}\", \"{{ site.github.owner_name }}/{{ site.github.repository_name }}\");</script>\n",
  "assets.json": "",
  "main.blocks": "<xml xmlns=\"https://developers.google.com/blockly/xml\"><variables></variables><block type=\"pxt-on-start\" x=\"0\" y=\"0\"></block></xml>",
  "main.ts": "\n",
  "pxt.json": "{\n    \"name\": \"Gems\",\n    \"description\": \"\",\n    \"dependencies\": {\n        \"device\": \"*\"\n    },\n    \"files\": [\n        \"main.blocks\",\n        \"main.ts\",\n        \"README.md\",\n        \"assets.json\",\n        \"tilemap.g.jres\",\n        \"tilemap.g.ts\"\n    ],\n    \"testFiles\": [\n        \"test.ts\"\n    ],\n    \"targetVersions\": {\n        \"target\": \"2.0.63\",\n        \"targetId\": \"arcade\"\n    },\n    \"supportedTargets\": [\n        \"arcade\"\n    ],\n    \"preferredEditor\": \"blocksprj\",\n    \"assetPack\": true\n}\n",
  "test.ts": "// tests go here; this will not be compiled when this package is used as an extension.\n",
  "tilemap.g.jres": "{\n    \"tile1\": {\n        \"data\": \"hwQQABAAAAAAAAAAAAAAAACIiIiIiIgAYIaIiIiIiAhgdnd3d3eHCGB2d3d3d4cIYHZ3d3d3hwhgdnd3d3eHCGB2EXd3d4cIYHYRd3d3hwhgdhF3d3eHCGB2ERF3d4cIYHYREXd3hwhgdnd3d3eHCGB2d3d3d4cIAGZmZmZmZgAAAAAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true,\n        \"displayName\": \"Gem1\"\n    },\n    \"tile2\": {\n        \"data\": \"hwQQABAAAAAAAAAAAADu7gAAAAAAAO7uAAAAAO7uIu4AAAAA7u4i7gAA7u4iIiLuAADu7iIiIu7u7iIiIiIi7u7uIiIiIiLuREQiESIiIu5ERCIRIiIi7gAAREQiIiLuAABERCIiIu4AAAAAREQi7gAAAABERCLuAAAAAAAAREQAAAAAAABERA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true,\n        \"displayName\": \"Gem2\"\n    },\n    \"tile3\": {\n        \"data\": \"hwQQABAAAAAAAAAAAAAAAAAAzMzMzAAAAMyqqqqqzAAAzKqqqqrMALCqqqqqqqoMsKqqqqqqqgywqqqqqqqqDLCqqqqqqqoMsKoRqqqqqgywqhGqqqqqDLCqqhGqqqoMsKqqEaqqqgwAu6qqqqq7AAC7qqqqqrsAAAC7u7u7AAAAAAAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true,\n        \"displayName\": \"Gem3\"\n    },\n    \"tile4\": {\n        \"data\": \"hwQQABAAAAAAAACIiAAAAAAAAIiIAAAAAACImZmIAAAAAIiZmYgAAACImZmZmYgAAIiZmZmZiABmmZmZmZmZiGaZmZmZmZmIZpkRmZmZmYhmmRGZmZmZiABmmRGZmWYAAGaZEZmZZgAAAGaZmWYAAAAAZpmZZgAAAAAAZmYAAAAAAABmZgAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true,\n        \"displayName\": \"Gem4\"\n    },\n    \"tile5\": {\n        \"data\": \"hwQQABAAAAAAAADu7u4AAAAAAO7u7gAAAADuVVVV7gAAAO5VVVXuAADuVVVVVVXuAO5VVVVVVe5EVVVVVVVV7kRVVVVVVVXuRFURVVVVVe5EVRFVVVVV7gBEVRFVVVXuAERVEVVVVe4AAERVVVVEAAAARFVVVUQAAAAAREREAAAAAABEREQAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true,\n        \"displayName\": \"Gem5\"\n    },\n    \"tile6\": {\n        \"data\": \"hwQQABAAAAAAAAAAAAAAAAAAAAAAAAAAAADAzMwMAAAAAMzMzMwAAADMMzMzM8wAADwzMzMzwwC7MzMzMzMzzLszMzMzMzPMuzMRMzMzM8y7MxEzMzMzzAA7MxEzM7MAALszETMzuwAAALu7u7sAAAAAsLu7CwAAAAAAAAAAAAAAAAAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true,\n        \"displayName\": \"Gem6\"\n    },\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myTiles\"\n    }\n}",
  "tilemap.g.ts": "// Auto-generated code. Do not edit.\nnamespace myTiles {\n    //% fixedInstance jres blockIdentity=images._tile\n    export const tile1 = image.ofBuffer(hex``);\n    //% fixedInstance jres blockIdentity=images._tile\n    export const tile2 = image.ofBuffer(hex``);\n    //% fixedInstance jres blockIdentity=images._tile\n    export const tile3 = image.ofBuffer(hex``);\n    //% fixedInstance jres blockIdentity=images._tile\n    export const tile4 = image.ofBuffer(hex``);\n    //% fixedInstance jres blockIdentity=images._tile\n    export const tile5 = image.ofBuffer(hex``);\n    //% fixedInstance jres blockIdentity=images._tile\n    export const tile6 = image.ofBuffer(hex``);\n\n    helpers._registerFactory(\"tile\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"Gem1\":\n            case \"tile1\":return tile1;\n            case \"Gem2\":\n            case \"tile2\":return tile2;\n            case \"Gem3\":\n            case \"tile3\":return tile3;\n            case \"Gem4\":\n            case \"tile4\":return tile4;\n            case \"Gem5\":\n            case \"tile5\":return tile5;\n            case \"Gem6\":\n            case \"tile6\":return tile6;\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n"
}
```
