# Tres en raya – Parte 1

## Introducción @showdialog

¡Te damos la bienvenida a **Tres en raya**! 🟡🟢🟣

En este mapa de habilidades crearás un divertido 🧩 juego de puzle en el que intercambias teselas para poner 3 o más símbolos iguales en fila. 🩵🩵🩵

![Idea del juego «Tres en raya»](/static/skillmap/3-in-a-row/match3.gif)

Mueve un ☐ cursor por el tablero, ↔️ intercambia teselas y forma filas para conseguir puntos. ⚠️ Pero ten cuidado: ¡si tu intercambio no forma ninguna fila, el juego se acaba!

## 🎨 Elegir el color de fondo

Vamos a poner un color de fondo ⬜ claro para nuestro juego.

---

- :tree: Desde la categoría ``||scene:Escenario||`` de la **caja de herramientas**, arrastra un bloque ``||scene:fijar color de fondo a||`` dentro del contenedor ``||loops(noclick):al iniciar||`` del área de trabajo

💡 _¡Sobre un fondo claro, las 🌈 teselas de colores se ven mejor!_

```blocks
// @highlight
scene.setBackgroundColor(13)
```

## Crear un objeto de selección

Ahora necesitamos un 👾 objeto (sprite) que haga de cursor y muestre qué teselas de la cuadrícula están seleccionadas.

---

- :paper plane: Desde la categoría ``||sprites:Objetos||``, arrastra un bloque ``||variables(sprites):fijar cursor a objeto del tipo Jugador||`` al final del contenedor ``||loops(noclick):al iniciar||``

~hint ¿Qué es un objeto (sprite)? 💡

---

Un **objeto** (sprite) es un elemento del juego con propiedades y comportamientos. Puede ser un personaje 😊, un enemigo 👿 o cualquier cosa ⭐ que se mueva o haga algo.

hint~

```blockconfig.local
let cursor: Sprite = null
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
```

```blocks
scene.setBackgroundColor(13)
// @highlight
let cursor = sprites.create(img`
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
```

## 📌 Colocar el cursor

Vamos a poner el cursor al principio en el centro de la 💻 pantalla.

---

- :paper plane: Desde ``||sprites:Objetos||``, arrastra el bloque ``||sprites:fijar posición de cursor||`` al final del contenedor ``||loops(noclick):al iniciar||``

💡 _La pantalla mide 160 píxeles de ancho y 120 píxeles de alto. ¡En **(80, 56)** el cursor queda más o menos en el centro!_

```blocks
scene.setBackgroundColor(13)
let cursor = sprites.create(img`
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
// @highlight
cursor.setPosition(80, 56)
```

## 📱 Preparar el mapa de teselas

¡Ahora vamos a construir el 𖣯 tablero de juego con un mapa de teselas!

---

- :tree: Desde la categoría ``||scene:Escenario||`` de la caja de herramientas, arrastra un bloque ``||scene:fijar mapa de teselas a||`` al final del contenedor ``||loops(noclick):al iniciar||``

- :mouse pointer: Haz clic en el recuadro gris para abrir el **editor de mapas de teselas**

- :mouse pointer: Abajo a la izquierda, pon el tamaño del mapa de teselas en **10 columnas** de ancho y **7 filas** de alto, y luego haz clic en **Listo**

![Tamaño del lienzo](/static/skillmap/3-in-a-row/canvasSize.png "Tamaño del lienzo")

- :lightbulb: **No dibujes nada todavía** en el mapa de teselas: ¡lo llenaremos con código!

~hint ¿Qué es un mapa de teselas? 💡

---

Un 📱 mapa de teselas es una cuadrícula en la que cada casilla puede contener una imagen de tesela de 16x16 píxeles. ¡Perfecto para juegos de puzle como este!

Nuestro tablero tendrá 10 teselas de ancho × 7 teselas de alto.

hint~

```blocks
scene.setBackgroundColor(13)
let cursor = sprites.create(img`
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
// @highlight
tiles.setCurrentTilemap(tilemap`level1`)
```

## 💎 Crear un arreglo de gemas

Vamos a añadir un arreglo con 🟩🟠🔷 símbolos (gemas brillantes) para llenar nuestro tablero.

- :arrays: En la sección **Avanzado** de la caja de herramientas, abre la categoría ``||arrays:Arreglos||``, arrastra un bloque ``||variables:fijar symbols a arreglo de||`` y colócalo al final del bloque ``||loops(noclick):al iniciar||``

- :mouse pointer: Haz clic en las casillas grises vacías del bloque ``||arrays(noclick):arreglo||`` y elige una gema diferente para cada una

~hint ¿Qué es un arreglo? 💡

---

Un arreglo es una colección de valores del mismo tipo. Imagina un arreglo como una fila de buzones 📫📫📫, cada uno con una ✉️ carta distinta dentro.

hint~

```blockconfig.local
let symbols: Image[] = []
symbols = [
assets.tile`Gem1`,
assets.tile`Gem2`,
assets.tile`Gem3`,
assets.tile`Gem4`,
assets.tile`Gem5`,
assets.tile`Gem6`,
]
```

```blocks
scene.setBackgroundColor(13)
let cursor = sprites.create(img`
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
// @highlight
let symbols = [assets.tile`Gem1`, assets.tile`Gem2`, assets.tile`Gem3`, assets.tile`Gem4`, assets.tile`Gem5`, assets.tile`Gem6`]
```

## 📥 Crear una función para llenar las teselas vacías

¡Vamos a construir una función que llene todas las casillas vacías del tablero con símbolos aleatorios! 🌈➡️⬜

---

- :function: En la sección **Avanzado** de la caja de herramientas, haz clic en ``||functions:Funciones||`` y luego en el botón **Crear una función...**

- :mouse pointer: Llama a la función **_fillEmptyTiles_** y haz clic en **Listo**

Así aparecerá un nuevo bloque de función en tu área de trabajo.

```blocks
function fillEmptyTiles () {
	
}
```

## 🔄 Añadir un bucle para encontrar teselas vacías

Ahora vamos a añadir código que encuentre todas las casillas ⬜ vacías del tablero.

---

- :loops: Desde ``||loops:Bucles||``, arrastra el bloque ``||loops:para el elemento value de list||`` dentro de la función ``||functions(noclick):fillEmptyTiles||``

- :mouse pointer: Haz clic en el menú desplegable ``||variables(noclick):value||`` y elige **Renombrar la variable...**

- :mouse pointer: Escribe **_emptyTile_** como nombre de la variable y haz clic en Aceptar

- :tree: Desde la categoría ``||scene:Escenario||`` de la caja de herramientas, arrastra un bloque ``||scene:matriz de todas las posiciones de [tile]||`` y colócalo en el bloque ``||loops(noclick):para el elemento||`` en lugar de la variable ``||variables(noclick):list||``

~hint ¿Qué hace esto? 💡

---

Este bucle encuentra cada posición de tesela vacía (transparente) del tablero. ¡Después llenaremos cada una con una gema!

hint~

```blocks
function fillEmptyTiles () {
    // @highlight
    for (let emptyTile of tiles.getTilesByType(assets.tile`transparency16`)) {
    }
}
```

## Llenar las teselas vacías con símbolos aleatorios

Dentro del bucle, ponemos en cada hueco vacío una 🎲 gema aleatoria de nuestro arreglo symbols.

---

- :tree: Desde la categoría ``||scene:Escenario||``, arrastra un bloque ``||scene:fijar [obtener valor aleatorio] a emptyTile||`` dentro del bucle ``||loops(noclick):para el elemento||``

```blockconfig.local
let symbols: Image[] = []
tiles.setTileAt(emptyTile, symbols._pickRandom())
```

```blocks
let symbols: Image[] = []
function fillEmptyTiles () {
    for (let emptyTile of tiles.getTilesByType(assets.tile`transparency16`)) {
        // @highlight
        tiles.setTileAt(emptyTile, symbols._pickRandom())
    }
}
```

## Llamar a la función de llenado

¡Ahora 📢 llamamos a nuestra función para que el tablero se llene al empezar el juego!

---

- :function: Desde la categoría ``||functions:Funciones||`` de la caja de herramientas, arrastra un bloque ``||functions:llamar fillEmptyTiles||`` al final del bloque ``||loops(noclick):al iniciar||``

```blocks
// @hide
function fillEmptyTiles () {}

scene.setBackgroundColor(13)
let cursor = sprites.create(img`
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
let symbols = [assets.tile`Gem1`, assets.tile`Gem2`, assets.tile`Gem3`, assets.tile`Gem4`, assets.tile`Gem5`, assets.tile`Gem6`]
// @highlight
fillEmptyTiles()
```

## 📶 Añadir la puntuación

La puntuación empieza en 0. Por cada fila que encuentres, ganas un punto.

---

- :id card: Desde ``||info:Información||``, arrastra el bloque ``||info:fijar puntaje a 0||`` al final del contenedor ``||loops(noclick):al iniciar||``.

```blocks
// @hide
function fillEmptyTiles () {}

scene.setBackgroundColor(13)
let cursor = sprites.create(img`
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
let symbols = [assets.tile`Gem1`, assets.tile`Gem2`, assets.tile`Gem3`, assets.tile`Gem4`, assets.tile`Gem5`, assets.tile`Gem6`]
fillEmptyTiles()
// @highlight
info.setScore(0)
```

## ¡Prueba tu juego!

- :binoculars: Mira la ventana del juego.

Deberías ver:
- ✅ Una cuadrícula llena de símbolos de colores aleatorios
- ✅ Un cursor (marco cuadrado negro) en el centro
- ✅ Una puntuación de 0 arriba a la derecha

Si algo no está bien, ¡vuelve atrás y revisa tu código!

Haz clic en **Listo** para seguir con los siguientes tutoriales. Allí aprenderás a mover tu cursor por la pantalla 🕹️ e ↔️ intercambiar teselas.

```blocks
scene.setBackgroundColor(13)
let cursor = sprites.create(img`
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
let symbols = [assets.tile`Gem1`, assets.tile`Gem2`, assets.tile`Gem3`, assets.tile`Gem4`, assets.tile`Gem5`, assets.tile`Gem6`]
fillEmptyTiles()
info.setScore(0)
function fillEmptyTiles () {
    for (let emptyTile of tiles.getTilesByType(assets.tile`transparency16`)) {
        tiles.setTileAt(emptyTile, symbols._pickRandom())
    }
}
```

```blockconfig.global
scene.setBackgroundColor(13)
let cursor: Sprite = null
cursor.setPosition(80, 56)
function fillEmptyTiles () {}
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
