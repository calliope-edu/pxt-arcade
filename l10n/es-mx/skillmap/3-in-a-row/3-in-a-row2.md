# Tres en raya – Parte 2

## 👀 Echa un vistazo a tu código

- :computer: En el tutorial anterior construimos nuestro 𖣯 tablero de juego.

- :computer: En este tutorial haremos que puedas 🕹️ **mover el cursor** y crearemos una función que 🔎 **busque** teselas iguales.

El código de la actividad anterior ya está en el área de trabajo.

Tómate un momento para ver qué hace este código antes de pasar al siguiente paso.

Si tu código no funciona, puedes elegir **Reemplazar mi código** abajo para usar un código inicial.

## Mover el cursor hacia arriba y hacia abajo

Ahora que tenemos el tablero listo, ¡vamos a hacer que el cursor rectangular se mueva por la pantalla con el joystick o las flechas!

Primero lo moveremos hacia arriba y hacia abajo.

---

- :game: Desde la categoría ``||controller:Controles||`` de la caja de herramientas, arrastra el grupo de bloques ``||controller:cuando botón subir presionado||`` a una zona libre del área de trabajo

💡 _Cada tesela mide 16x16 píxeles, así que nos movemos 16 píxeles cada vez. Moverse hacia ⬆️ ARRIBA significa restar al valor de **y** (el eje vertical)_

- :game: Desde ``||controller:Controles||``, arrastra otro grupo de bloques ``||controller:cuando botón subir presionado||`` al área de trabajo. Puede que veas que los bloques se vuelven grises y se desactivan. ¡Enseguida lo arreglamos!

- :mouse pointer: Haz clic en el desplegable **subir** del bloque y cambia la dirección a **bajar**

- :mouse pointer: En el bloque ``||controller:cuando botón bajar presionado||``, cambia el valor de **y** a **16** positivo

```blocks
let cursor: Sprite = null
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.y += -16
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.y += 16
})
```

```blockconfig.local
let cursor: Sprite = null
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.y += -16
})
```

## Mover el cursor a la izquierda y a la derecha

Ahora vamos a mover el cursor a la izquierda y a la derecha por el tablero.

---

- :game: Desde la categoría ``||controller:Controles||`` de la caja de herramientas, arrastra el grupo de bloques ``||controller:cuando botón izquierda presionado||`` a una zona libre del área de trabajo

- :game: Desde ``||controller:Controles||``, arrastra otro grupo de bloques ``||controller:cuando botón izquierda presionado||`` al área de trabajo

- :mouse pointer: En este segundo grupo de bloques, haz clic en el desplegable **izquierda** y cambia la dirección a **derecha**

💡 _Moverse a la ↔️ derecha y a la izquierda significa cambiar el valor de **x** (el eje horizontal)_

- :mouse pointer: En el bloque ``||controller:cuando botón derecha presionado||``, cambia el valor de x a **16** positivo

~hint ¿Te lías con x e y? 💡

---

- **x** es la posición horizontal (izquierda/derecha)
  - Valor negativo (➖) = moverse a la izquierda ⬅️
  - Valor positivo (➕) = moverse a la derecha ➡️
- **y** es la posición vertical (arriba/abajo)
  - Valor negativo (➖) = moverse hacia arriba ⬆️
  - Valor positivo (➕) = moverse hacia abajo ⬇️

hint~

```blocks
let cursor: Sprite = null
controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.x += -16
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.x += 16
})
```

```blockconfig.local
let cursor: Sprite = null
controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    cursor.x += -16
})
```

## 🧪 ¡Prueba el movimiento del cursor!

- :binoculars: ¡Mueve tu cursor por la cuadrícula con el 🕹️ joystick o las flechas!

El cursor debería saltar de tesela en tesela, siempre exactamente ☐ una casilla.

## 💞 Crear la función para buscar filas

¡Ahora vamos a crear una función que 🔎 encuentre y 🚫 elimine las teselas iguales!

---

- :function: Abre la categoría ``||functions:Funciones||`` de la caja de herramientas y haz clic en **Crear una función...**

- :mouse pointer: Llámala **_clearMatches_** y haz clic en **Listo**

```blocks
function clearMatches () {
	
}
```

## Recordar si se encontraron filas

Necesitamos saber si se ha eliminado alguna fila. Para eso usamos una variable booleana.

---

- :variables: Abre la categoría ``||variables:Variables||`` y haz clic en **Crear una variable...**

- :mouse pointer: Escribe **_cleared_** como nombre y haz clic en **Aceptar**

- :variables: Desde el menú ``||variables(noclick):Variables||``, arrastra un bloque ``||variables:fijar cleared a 0||`` dentro de la función ``||functions(noclick):clearMatches||``

- :random: Desde ``||logic:Lógica||``, arrastra un bloque ``||logic:<falso>||`` dentro del bloque ``||variables(noclick):fijar cleared||`` para sustituir el **0**

Así ``||variables(noclick):cleared||`` se pone en **falso** al principio de cada comprobación.

~hint ¿Qué es un booleano? 💡

---
Una variable booleana contiene el valor ✅ **verdadero** o ❌ **falso**. Con ella puedes controlar muy bien lo que pasa en un programa.

hint~

```blocks
let cleared = false
function clearMatches () {
    // @highlight
    cleared = false
}
```

## 🔄 Recorrer cada tipo de símbolo

Tenemos que buscar filas de cada 🟩🟠🔷 símbolo por separado.

---

- :loops: Desde ``||loops:Ciclos||``, arrastra un bloque ``||loops:para el elemento value de list||`` dentro de la función ``||functions(noclick):clearMatches||``, después del bloque ``||variables(noclick):fijar cleared||``.

- :mouse pointer: En el bloque ``||loops(noclick):para el elemento||``, haz clic en el desplegable ``||variables(noclick):value||`` y elige **Renombrar la variable...**

- :mouse pointer: Escribe **_gem_** como nombre de la variable y haz clic en Aceptar

- :mouse pointer: Ahora haz clic en el desplegable ``||variables(noclick):list||`` y elige el arreglo ``||variables(noclick):symbols||``.

```blocks
let symbols: Image[] = []
let cleared = false
function clearMatches () {
    cleared = false
    // @highlight
    for (let gem of symbols) {
    }
}
```

## Encontrar filas con el Escáner de teselas

¡Ahora vamos a usar una extensión especial llamada 🔎 **Escáner de teselas** (Tile Scanner) para encontrar filas de tres!

---

- :loops: Desde ``||loops:Ciclos||``, arrastra otro bloque ``||loops:para el elemento value de list||`` y colócalo dentro del bucle ``||loops(noclick):para el elemento||`` que ya tienes.

- :mouse pointer: En este bloque ``||loops(noclick):para el elemento||``, haz clic en el desplegable ``||variables(noclick):gem||`` y elige **Nueva variable...**

- :mouse pointer: Escribe **_location_** como nombre de la variable y haz clic en Aceptar

💡 _A los bucles dentro de otros bucles se les llama 🪺 "bucles anidados"_

- :binoculars: Desde la categoría ``||tileScanner:Escáner de teselas||`` de la caja de herramientas, arrastra el bloque ``||tileScanner:buscar líneas horizontales o verticales que cumplan tile||`` y sustituye con él la variable ``||variables(noclick):list||`` del bloque ``||loops(noclick):para el elemento location||``

~hint ¿Qué hace esto? 💡

---

Este bloque busca líneas ↔️ horizontales o ↕️ verticales con 🔷🔷🔷 3 teselas iguales seguidas y devuelve los resultados como un arreglo de posiciones.

hint~

```blocks
let symbols: Image[] = []
let cleared = false
function clearMatches () {
    cleared = false
    for (let gem of symbols) {
        // @highlight
        for (let location of tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)) {
        }
    }
}
```

## Eliminar las teselas encontradas

¡Cuando encontremos una fila, eliminamos esas teselas!

---

- :binoculars: Desde ``||tileScanner:Escáner de teselas||``, arrastra un bloque ``||tileScanner:fijar tile en myLocations||`` y colócalo dentro del bucle ``||loops(noclick):para el elemento||`` interior

- :mouse pointer: Arrastra la variable ``||variables(noclick):location||`` fuera del bloque ``||loops(noclick):para el elemento||`` y colócala en el bloque ``||tileScanner(noclick):fijar tile||`` en lugar de ``||variables(noclick):myLocations||``

¡Así se borran las teselas encontradas! ⛔⛔⛔

```blocks
let symbols: Image[] = []
let cleared = false
function clearMatches () {
    cleared = false
    for (let gem of symbols) {
        for (let location of tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)) {
            // @highlight
            tileScanner.setTileAtLocations(location, assets.tile`transparency16`)
        }
    }
}
```

## ♫ ¡Añadir música y efectos!

¡Vamos a celebrar la fila con un ♫ sonido y 🎉 efectos!

---

Añade estos bloques dentro del bucle ``||loops(noclick):para||`` interior:

- :paper plane: Desde ``||sprites:Objetos||``, arrastra un bloque ``||sprites:cursor empieza confeti efecto||`` y colócalo después del bloque ``||tileScanner(noclick):fijar tile||``

- :headphones: Desde ``||music:Música||``, arrastra un bloque ``||music:reproducir sonido||`` y colócalo después del bloque ``||sprites(noclick):empieza efecto||``

```blocks
let symbols: Image[] = []
let cleared = false
let cursor: Sprite = null
function clearMatches () {
    cleared = false
    for (let gem of symbols) {
        for (let location of tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)) {
            tileScanner.setTileAtLocations(location, assets.tile`transparency16`)
            // @highlight
            cursor.startEffect(effects.confetti, 500)
            // @highlight
            music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
        }
    }
}
```

```blockconfig.local
let cursor: Sprite = null
cursor.startEffect(effects.confetti, 500)
music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
```

## 🥇 Poner cleared en verdadero y dar un punto

Como hemos encontrado una fila, ponemos la variable booleana **cleared** en ✅ verdadero y sumamos un punto a nuestra 📝 puntaje.

---

- :variables: Desde la categoría ``||variables:Variables||`` de la caja de herramientas, arrastra un bloque ``||variables:fijar||`` y colócalo después del bloque ``||music(noclick):reproducir sonido||``

- :mouse pointer: En el bloque ``||variables(noclick):fijar||``, haz clic en el desplegable con el nombre de la variable y elige la variable ``||variables(noclick):cleared||``

- :random: Desde ``||logic:Lógica||``, arrastra un bloque ``||logic:<verdadero>||`` dentro del bloque ``||variables(noclick):fijar cleared||`` para sustituir el **0**

- :id card: Desde ``||info:Información||``, arrastra un bloque ``||info:cambiar puntaje por 1||`` y colócalo después del bloque ``||variables(noclick):fijar cleared||``

```blocks
let symbols: Image[] = []
let cleared = false
let cursor: Sprite = null
function clearMatches () {
    cleared = false
    for (let gem of symbols) {
        for (let location of tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)) {
            tileScanner.setTileAtLocations(location, assets.tile`transparency16`)
            cursor.startEffect(effects.confetti, 500)
            music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
            // @highlight
            cleared = true
            // @highlight
            info.changeScoreBy(1)
        }
    }
}
```

## Volver a llenar las teselas vacías después de eliminar

Después de eliminar las filas, tenemos que llenar las casillas vacías con nuevos 🟩🟠🔷 símbolos. ¡Por suerte ya tenemos una función para eso!

---

- :function: Desde la categoría ``||functions:Funciones||`` de la caja de herramientas, arrastra un bloque ``||functions:llamar fillEmptyTiles||`` después del final de los dos bucles "para" (pero todavía dentro de la función ``||functions(noclick):clearMatches||``)

```blocks
let cursor: Sprite = null
let symbols: Image[] = []
let cleared = false
// @hide
function fillEmptyTiles () {}
function clearMatches () {
    cleared = false
    for (let gem of symbols) {
        for (let location of tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)) {
            tileScanner.setTileAtLocations(location, assets.tile`transparency16`)
            cursor.startEffect(effects.confetti, 500)
            music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
            cleared = true
            info.changeScoreBy(1)
        }
    }
    // @highlight
    fillEmptyTiles()
}
```

## ❌ Fin del juego si no se forma ninguna fila

Si después de recorrer el bucle anidado para cada 🔷 gema no hemos eliminado ninguna tesela, perdemos el juego. 😞

---

- :random: Desde ``||logic:Lógica||``, arrastra un bloque ``||logic:si <verdadero> entonces||`` y colócalo después de la llamada a ``||functions(noclick):fillEmptyTiles||``

- :random: Desde ``||logic:Lógica||``, arrastra un bloque ``||logic:no < >||`` dentro del bloque ``||logic(noclick):si <verdadero> entonces||`` para sustituir ``||logic(noclick):<verdadero>||``

- :variables: Desde ``||variables:Variables||``, arrastra una variable ``||variables:cleared||`` dentro del bloque ``||logic(noclick):no||``

- :circle: Desde el menú ``||game:Juego||``, arrastra un bloque ``||game:fin del juego||`` dentro del bloque ``||logic(noclick):si <no cleared> entonces||`` y pon el interruptor en **PERDER**

~hint ¿Qué hace este código? 💡

---

Si ``||variables(noclick):cleared||`` sigue siendo ❌ **falso** al final de nuestros bucles (no se eliminó nada), no se encontró ninguna fila. El juego termina porque el intercambio no formó ninguna fila 🥺

hint~

```blocks
let symbols: Image[] = []
let cleared = false
let cursor: Sprite = null
// @hide
function fillEmptyTiles () {}
function clearMatches () {
    cleared = false
    for (let gem of symbols) {
        for (let location of tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)) {
            tileScanner.setTileAtLocations(location, assets.tile`transparency16`)
            cursor.startEffect(effects.confetti, 500)
            music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
            cleared = true
            info.changeScoreBy(1)
        }
    }
    fillEmptyTiles()
    // @highlight
    if (!(cleared)) {
        // @highlight
        game.gameOver(false)
    }
}
```

## 🤩 ¡Muy bien hecho!

👏 ¡Tu juego está avanzando un montón!

Haz clic en **Listo** para ir a la última parte del mapa de habilidades. Allí programarás cómo se ↔️ intercambian las teselas.

```template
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
function fillEmptyTiles () {}
let gem: Image = null
tileScanner.scanForLines(tileScanner.LineType.HorizontalOrVertical, tileScanner.tileIs(gem), 3)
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
