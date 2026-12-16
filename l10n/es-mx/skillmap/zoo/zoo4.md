# Dale de comer al panda

## 1. Dale de comer al panda

**🎋 ¡Hora de comer! 🎋**

El panda favorito de todos los visitantes tiene hambre. Vamos a
escribir código para darle un bambú bien rico.

---

- :binoculars:  Mira el código de tu espacio de trabajo.
Debería sonarte. 

¿Recuerdas qué hace cada bloque?


## 2. Consigue bambú

**Primero necesitas algo de bambú.**

---

- :game:  Arrastra desde ``||controller:Controles||`` un contenedor  
``||controller:cuando botón [A] presionado ||``  
al espacio de trabajo.

- :paper plane:  Engancha dentro un bloque nuevo  
``||variables(sprites):fijar [miSprite] a objeto [ ] de tipo [Jugador]||``.

- :mouse pointer:  Asegúrate de cambiar el tipo a ``||sprites:Comida||``, luego haz clic en
el cuadrado gris y dibuja en el **editor de imágenes** un rico trozo de bambú.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    let miSprite = sprites.create(img`
        . . . . . . . . . 6 7 . . . . .
        . . 7 . . . . . . 6 7 . . . . .
        . . 7 7 . . . . . 6 6 . . . . .
        . . 7 7 . . 6 . . 8 8 . . . . .
        . . 7 7 . . 6 . . 6 7 7 . . . .
        . . 6 7 6 . 6 . . 6 7 7 . . . .
        . . 6 6 7 . 6 . . 6 7 7 6 7 7 .
        7 7 8 8 7 6 6 . . 6 7 7 7 7 . .
        . . 7 7 7 6 . 6 . 6 6 7 6 . . .
        . . . 8 6 6 . 6 . 8 7 8 8 . . .
        . . . 6 6 6 . 6 . 6 7 7 6 . . .
        . . . 6 6 7 . . 6 . 7 7 . 7 . .
        . . . 6 6 6 6 6 6 . 7 6 7 . . .
        . . . . 8 8 8 . . . 6 6 . . . .
        . . . . 6 7 6 . 7 7 6 6 . . . .
        . . . . 6 6 6 . . 7 6 . . . . .
        `, SpriteKind.Food)
})
```


## 3. ¡Pruébalo!  @showdialog

**Pulsa el botón Ⓐ**

---

Mira en la ventana del juego qué pasa.


## 4. Reparte el bambú al azar

**¡Hora de repartir el bambú por el recinto del panda!**

---

- :paper plane:  Toma de ``||sprites:Objetos||`` un bloque  
``||sprites:establecer [miSprite] en la posición x [0] y [0]||``  
y ponlo al **final** del contenedor  
``||controller:cuando botón [A] presionado ||``.

- :calculator:  Toma de ``||math:Matemáticas||`` dos bloques de valor  
``||math:elegir al azar entre [0] y [10]||``  
y sustituye con ellos los valores **x** e **y** del nuevo bloque **fijar posición**.

- :mouse pointer:  Prueba distintos números y mira cómo influyen en dónde cae el bambú **al azar** en la pantalla.


```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    let miSprite = sprites.create(img`
        . . . . . . . . . 6 7 . . . . .
        . . 7 . . . . . . 6 7 . . . . .
        . . 7 7 . . . . . 6 6 . . . . .
        . . 7 7 . . 6 . . 8 8 . . . . .
        . . 7 7 . . 6 . . 6 7 7 . . . .
        . . 6 7 6 . 6 . . 6 7 7 . . . .
        . . 6 6 7 . 6 . . 6 7 7 6 7 7 .
        7 7 8 8 7 6 6 . . 6 7 7 7 7 . .
        . . 7 7 7 6 . 6 . 6 6 7 6 . . .
        . . . 8 6 6 . 6 . 8 7 8 8 . . .
        . . . 6 6 6 . 6 . 6 7 7 6 . . .
        . . . 6 6 7 . . 6 . 7 7 . 7 . .
        . . . 6 6 6 6 6 6 . 7 6 7 . . .
        . . . . 8 8 8 . . . 6 6 . . . .
        . . . . 6 7 6 . 7 7 6 6 . . . .
        . . . . 6 6 6 . . 7 6 . . . . .
        `, SpriteKind.Food)
        //@highlight
    miSprite.setPosition(randint(10, 150), randint(10, 110))
})
```


## 5. Comida para el panda

**Pulsa el botón Ⓐ (o la barra espaciadora)** para dejarle comida al panda.


## 6. Ayuda al panda

**Vaya, al panda le cuesta encontrar la comida... ¡vamos a ayudarle!**

---

- :paper plane:  Abre ``||sprites:Objetos||`` y arrastra un bloque  
``||sprites:establecer [miEnemigo] sigue [miSprite]||``   
al **final**
del contenedor ``||controller:cuando botón A presionado||``.

- :mouse pointer:  Cambia el primer valor de variable a ``||variables(noclick):panda||`` y prueba tu código en la ventana del juego.

```blocks
let panda:Sprite = null;
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    let miSprite = sprites.create(img`
        . . . . . . . . . 6 7 . . . . .
        . . 7 . . . . . . 6 7 . . . . .
        . . 7 7 . . . . . 6 6 . . . . .
        . . 7 7 . . 6 . . 8 8 . . . . .
        . . 7 7 . . 6 . . 6 7 7 . . . .
        . . 6 7 6 . 6 . . 6 7 7 . . . .
        . . 6 6 7 . 6 . . 6 7 7 6 7 7 .
        7 7 8 8 7 6 6 . . 6 7 7 7 7 . .
        . . 7 7 7 6 . 6 . 6 6 7 6 . . .
        . . . 8 6 6 . 6 . 8 7 8 8 . . .
        . . . 6 6 6 . 6 . 6 7 7 6 . . .
        . . . 6 6 7 . . 6 . 7 7 . 7 . .
        . . . 6 6 6 6 6 6 . 7 6 7 . . .
        . . . . 8 8 8 . . . 6 6 . . . .
        . . . . 6 7 6 . 7 7 6 6 . . . .
        . . . . 6 6 6 . . 7 6 . . . . .
        `, SpriteKind.Food)
    miSprite.setPosition(randint(10, 150), randint(10, 110))
    //@highlight
    panda.follow(miSprite)
})
```

## 7. ¡Que aproveche!

**😋 Hora de zampar 😋**

Podemos ayudar al panda a encontrar sus tentempiés ejecutando código cuando el
panda se **superpone** con el bambú.

---

- :paper plane:  Saca de ``||sprites:Objetos||`` un contenedor  
``||sprites:cuando el [sprite] de tipo [Jugador] coincide con [otroSprite] de tipo [Jugador]||``  
y déjalo en el espacio de trabajo.

- :mouse pointer:  Haz clic en el segundo menú desplegable ``||sprites:Jugador||``
y elige **Comida**.

```blocks

sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
})
```

## 8. Destruye el objeto

- :paper plane:  Ahora toma un bloque  
``||sprites:destruir [miSprite] ⊕||``  
de ``||sprites:Objetos||``
y ponlo dentro del contenedor **se superpone**.

- :mouse pointer:  Toma ``||variables(noclick):otroSprite||`` de la cabecera del contenedor **se superpone** y arrástralo hacia abajo para sustituir ``||variables(noclick):miSprite||`` en el bloque **destruir**.

![Ejemplo de cómo se arrastra la variable otroSprite desde el contenedor al otro bloque](static/skillmap/zoo/overlaps-food-sprite.gif "¡Así se hace!")

```blocks

}
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
    //@highlight
    otroSprite.destroy()
})
```


## 9. Efectos especiales

- :mouse pointer:  Haz clic en el símbolo más del bloque  
``||sprites:destruir [otroSprite] ⊕||``   
para añadir un efecto que se reproduzca cuando el panda empiece a zampar. 

_💡 ¡Aquí quedan bien tanto **spray** como **disintegrate**!_



```blocks

}
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
    //@highlight
    otroSprite.destroy(effects.spray, 500)
})
```


## 10. Panda satisfecho

**¡Muy bien hecho!**

¡El panda se está dando un buen festín!

Prueba tu juego en la ventana del juego y, cuando termines,
haz clic en **Listo** para seguir tu recorrido por el zoo.




```customts
tiles.setTilemap(tilemap`level1`)
```

```template
let panda = sprites.create(img`
    . f f f . . . . f f f . . . . .
    f c c c f f f f c c c f . . . .
    f c a d 1 1 1 1 d a c f . . . .
    f a d 1 1 1 1 1 1 d f . . . . .
    . f c c c 1 1 c c c d f . . . .
    . f c f c 1 1 c f c d f f f . .
    . f c c 1 c c 1 c c f d c c f .
    . f d 1 1 f f 1 1 d f 1 1 c c f
    . . f d d d d d d a c 1 1 1 c f
    . . f c 1 1 1 1 1 c c 1 1 1 c f
    . . f c 1 1 1 1 1 c c 1 1 1 c f
    . . f c f f f f f c c 1 1 c c f
    . . f c f . . . f c f f f f c f
    . . f f . . . . f f . . . . f f
    `, SpriteKind.Player)
panda.setVelocity(randint(20, 50), randint(40, 60))
panda.setBounceOnWall(true)
```



```assetjson
{
  "README.md": " ",
  "assets.json": "",
  "images.g.jres": "{\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myImages\"\n    }\n}",
  "images.g.ts": "// Auto-generated code. Do not edit.\nnamespace myImages {\n\n    helpers._registerFactory(\"image\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"animation\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n",
  "main.blocks": "<xml xmlns=\"https://developers.google.com/blockly/xml\"><variables><variable type=\"KIND_SpriteKind\" id=\"*(U`8Cz%UdX%QVrRLAj]\">Player</variable><variable type=\"KIND_SpriteKind\" id=\",p#pZ[t5Tx3AJuLMboP?\">Projectile</variable><variable type=\"KIND_SpriteKind\" id=\"YMZp[xD?jgxk5yDV=q;C\">Food</variable><variable type=\"KIND_SpriteKind\" id=\"M;=(qFqSV|s///LTH|kZ\">Enemy</variable><variable type=\"KIND_SpriteKind\" id=\"s%O)x$i~/?,4ZPs%k;E5\">Animal</variable><variable id=\"|2r#YO`9Pls^yzC3lc4/\">panda</variable><variable id=\"A)F#HAC#}PGF8r].R!k@\">bamboo</variable><variable id=\"sd/oyN~_[Y/M*O1?~z[U\">miSprite</variable><variable id=\"lvyeJH`H_zT4C_`*RWL`\">miEnemigo</variable></variables><block type=\"pxt-on-start\" x=\"0\" y=\"0\"><statement name=\"HANDLER\"><block type=\"tilemap_editor\"><field name=\"tilemap\">tilemap`level1`</field><data>{\"commentRefs\":[],\"fieldData\":{\"tilemap\":\"level1\"}}</data></block></statement></block></xml>",
  "main.ts": "namespace SpriteKind {\n    export const Animal = SpriteKind.create()\n}\ntiles.setTilemap(tilemap`level1`)\n",
  "pxt.json": "{\n    \"name\": \"Feed the Panda\",\n    \"description\": \"\",\n    \"dependencies\": {\n        \"device\": \"*\"\n    },\n    \"files\": [\n        \"main.blocks\",\n        \"main.ts\",\n        \"README.md\",\n        \"assets.json\",\n        \"tilemap.g.jres\",\n        \"tilemap.g.ts\",\n        \"images.g.jres\",\n        \"images.g.ts\"\n    ],\n    \"targetVersions\": {\n        \"branch\": \"v1.3.49\",\n        \"tag\": \"v1.3.49\",\n        \"commits\": \"https://github.com/microsoft/pxt-arcade/commits/cc243b20c0547dd26f27296be900f62d5c04211b\",\n        \"target\": \"1.3.49\",\n        \"pxt\": \"6.8.37\"\n    },\n    \"preferredEditor\": \"blocksprj\"\n}\n",
  "tilemap.g.jres": "{\n    \"transparency16\": {\n        \"data\": \"hwQQABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==\",\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"tilemapTile\": true\n    },\n    \"level1\": {\n        \"id\": \"level1\",\n        \"mimeType\": \"application/mkcd-tilemap\",\n        \"data\": \"MTAwYTAwMDgwMDAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMA==\",\n        \"tileset\": [\n            \"myTiles.transparency16\",\n            \"sprites.castle.tileGrass1\"\n        ],\n        \"displayName\": \"level1\"\n    },\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myTiles\"\n    }\n}",
  "tilemap.g.ts": "// Auto-generated code. Do not edit.\nnamespace myTiles {\n    //% fixedInstance jres blockIdentity=images._tile\n    export const transparency16 = image.ofBuffer(hex``);\n\n    helpers._registerFactory(\"tilemap\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"level1\":\n            case \"level1\":return tiles.createTilemap(hex`0a0008000101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101`, img`\n. . . . . . . . . . \n. . . . . . . . . . \n. . . . . . . . . . \n. . . . . . . . . . \n. . . . . . . . . . \n. . . . . . . . . . \n. . . . . . . . . . \n. . . . . . . . . . \n`, [myTiles.transparency16,sprites.castle.tileGrass1], TileScale.Sixteen);\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"tile\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"transparency16\":return transparency16;\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n"
}
```
