# Una tarjeta más grande
### @explicitHints true


## {Introducción @showdialog}

Ya has diseñado una tarjeta: ¡ahora vamos a convertirla en algo muy especial!

![Con cariño](/static/skillmap/story/story2.gif "¿Por qué a los peces tropicales les gusta el agua salada?" )


## {Paso 2}

El código de una tarjeta sencilla ya está en el área de trabajo.<br/>
✉️ 💌 ✉️

---

- :mouse pointer:  Puedes ampliar esta tarjeta o convertirla en algo totalmente diferente.


💡 **Consejo:** _Si tu código no funciona y no descubres por qué, haz clic en_<br/>
**"Reemplazar mi código"**<br/>
_para cambiar los bloques de tu área de trabajo por un nuevo código de inicio._



#### ~ tutorialhint
```blocks
scene.setBackgroundImage(storySprites.halloween)
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top)
effects.confetti.startScreenEffect()
```



## {Paso 3}

Añade música que suene cuando se pulse el **botón (A)**.

---

- :game:  Arrastra desde la categoría ``||controller: Controles||``
```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.InBackground)
})
```
a **una zona vacía** del área de trabajo.


- :mouse pointer:  Haz clic en el recuadro gris vacío para abrir el editor de música y ¡compón tu propia canción!


~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![Añadir bloques para hacer música](/static/skillmap/story/step2-3.gif " " )

hint~


#### ~ tutorialhint
``` blocks
//@highlight
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    //@highlight
    music.play(music.createSong(hex`0078000408020108001c000e050046006603320000040a002d000000640014000132000201000244000000040002222c04000800012508000c000220250c00100002222a10001400031d242a14001800012518001c00021b221c002000012720002400012a24002800031d2427`), music.PlaybackMode.InBackground)
})
```




## {Paso 4}

**Pruébalo.**

- :binoculars: Mira la ventana del juego y pulsa el **botón A** (o la barra espaciadora) para escuchar tu música.

💡 _Puede que tengas que activar el sonido junto a la ventana del juego para oír tu música._


![No olvides activar el sonido]( /static/skillmap/assets/sound-on.gif "Imagen del botón de sonido a la derecha de la ventana del juego" )




## {Paso 5}

**Qué sorpresa tan bonita**

Añade otro mensaje a tu tarjeta para demostrar que piensas en alguien.

---

- :circle:  Toma de ``||game:Juego||``
```block
    game.showLongText("To the greatest Earth I know", DialogLayout.Bottom)
```
y colócalo **abajo del todo** dentro del contenedor<br/>
``||controller(noclick):cuando botón [A] [presionado]||``.


- :mouse pointer:  Cambia el mensaje para que encaje con el resto de tu proyecto.

~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![Añadir un mensaje de la categoría Juego](/static/skillmap/story/step2-5.gif " " )
hint~

```blockconfig.local
game.showLongText("To the greatest Earth I know", DialogLayout.Bottom)
```

#### ~ tutorialhint
``` blocks

controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    music.play(music.createSong(hex`0078000408020108001c000e050046006603320000040a002d000000640014000132000201000244000000040002222c04000800012508000c000220250c00100002222a10001400031d242a14001800012518001c00021b221c002000012720002400012a24002800031d2427`), music.PlaybackMode.InBackground)

    //@highlight
    game.showLongText("Happy Earth Day", DialogLayout.Bottom)
})

```


## {Paso 6}

**🎨 Hazlo brillar 🎨**<br/>
Decora el marco del texto para que todo combine bien.

---

- :circle:  Toma de ``||game:Juego||``
```block
game.setDialogFrame(img`.`)
```
y colócalo **arriba del todo** dentro del contenedor<br/>
``||controller(noclick):cuando botón [A] [presionado]||``<br/>
que ya está en tu área de trabajo.


- :mouse pointer:  Elige un diseño haciendo clic en el recuadro vacío y
escogiendo otra cosa de la **Galería**.

~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![Cambiar el marco](/static/skillmap/story/step2-6.gif " " )
hint~


#### ~ tutorialhint
``` blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    //@highlight
    game.setDialogFrame(sprites.dialog.mediumLeaf1)
    music.play(music.createSong(hex`0078000408020108001c000e050046006603320000040a002d000000640014000132000201000244000000040002222c04000800012508000c000220250c00100002222a10001400031d242a14001800012518001c00021b221c002000012720002400012a24002800031d2427`), music.PlaybackMode.InBackground)


    game.showLongText("Happy Earth Day", DialogLayout.Bottom)
    })

```



## {Paso 7}

**Pruébalo otra vez.**

- :binoculars: Mira la ventana del juego y pulsa el
**botón A** (o la barra espaciadora) para ver tu texto y escuchar tu música.





## {Paso 8}

**El toque final 🎀**

Cambia el color del texto para que combine bien con tu fondo.

---

- :circle:  Toma de ``||game:Juego||``
```block
game.setDialogTextColor(1)
```
y colócalo **arriba del todo** dentro del bloque<br/>
``||controller(noclick):cuando botón [A] [presionado]||``<br/>
de tu área de trabajo.


- :mouse pointer:  **Haz clic en el recuadro de color** y elige un color que vaya bien con tu mensaje.  <br/><br/>
No pasa nada si tienes que cambiarlo unas cuantas veces hasta que quede bien.


~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![La galería de fondos](/static/skillmap/story/step2-8.gif "Cambiar entre editor y galería" )
hint~


#### ~ tutorialhint
``` blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    //@highlight
    game.setDialogTextColor(1)
    game.setDialogFrame(sprites.dialog.mediumLeaf1)
    music.play(music.createSong(hex`0078000408020108001c000e050046006603320000040a002d000000640014000132000201000244000000040002222c04000800012508000c000220250c00100002222a10001400031d242a14001800012518001c00021b221c002000012720002400012a24002800031d2427`), music.PlaybackMode.InBackground)

    game.showLongText("Happy Earth Day", DialogLayout.Bottom)
    })
```



## {Paso 9}

**Mira tu tarjeta terminada.**

- :binoculars: Mira la ventana del juego y pulsa el
**botón A** (o la barra espaciadora) para ver cómo queda ahora tu texto.





## {Terminado}

**✨ Enhorabuena ✨**

¡Has diseñado una tarjeta que alegraría a cualquier amigo o amiga!



~hint ¿Cómo comparto mi tarjeta?💡

---

**¿Quieres compartir tu proyecto?**

Haz clic en "Listo" para volver al mapa de habilidades y busca el botón de compartir abajo a la derecha.

![Comparte tu tarjeta](/static/skillmap/assets/share.gif )

hint~



Haz clic en **Listo** para volver al mapa de habilidades y compartir tu tarjeta con un amigo o una amiga. Después pasarás al siguiente nivel, ¡en el que contarás un chiste!


```blockconfig.global
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top)
game.showLongText("Happy Earth Day", DialogLayout.Bottom)
game.setDialogTextColor(1)
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.InBackground)
})
```


```package
carnival=github:microsoft/arcade-carnival#v0.0.7
```


```template
scene.setBackgroundImage(storySprites.world)
carnival.addLabelTo("You Are Awesome", carnival.Areas.Bottom)
effects.confetti.startScreenEffect()
```

```ghost
scene.setBackgroundColor(1)
    game.setDialogTextColor(1)
    game.setDialogFrame(img`
        88888..8888888888888888....88888.
        87768888777877787778777888867778.
        87777686767876767678767688777778.
        87767767667676676676766786776768.
        8677676767767767677677678676778..
        .877768777686767776867678667768..
        .886668888888888888888888886688..
        .888888866666666666666668877768..
        88677786666666666666666668766778.
        87766686666666666666666668776678.
        87667786666666666666666668677778.
        87777686666666666666666668866888.
        88866886666666666666666668677778.
        87777686666666666666666668776678.
        87667786666666666666666668666778.
        87766786666666666666666668777688.
        88677786666666666666666668766778.
        87766686666666666666666668776678.
        87667786666666666666666668677778.
        87777686666666666666666668866888.
        88866886666666666666666668677778.
        87777686666666666666666668776678.
        87667786666666666666666668666778.
        87766786666666666666666668777688.
        .867778866666666666666668888888..
        .886688888888888888888888866688..
        .867766876768677767686777867778..
        .8776768767767767677677676767768.
        86767768766767667667676676776778.
        87777788676787676767876768677778.
        87776888877787778777877788886778.
        88888..88888888888888888....8888.
        .................................
        `)
    game.showLongText("You are so special", DialogLayout.Bottom)
```


```assetjson

{
  "README.md": " ",
  "assets.json": "",
  "images.g.jres": "{\n    \"song2\": {\n        \"data\": \"0078000408060107001c00020a006400f401640000040000000000000000000000000000000000a80000000200012504000600012508000c0001270e001000012514001800012a18001e00012920002200012524002600012528002c0001272e003000012534003800012c38003e00012a40004200012544004600012548004c0001314c005000012e50005200012a52005400012a54005600012956005800012958005a0001275a006200012762006600013068006c0001306e007400012e76007c00012a7e008000012c82008400012a\",\n        \"mimeType\": \"application/mkcd-song\",\n        \"displayName\": \"birthday\"\n    },\n    \"song1\": {\n        \"data\": \"0078000408020202001c00010a006400f40164000004000000000000000000000000000500000077000000040002423c0400080002413a08000c00023f380c001000023d3610001400023c3514001800023d3618001c00023f381c002000023c3522002400023d3624002600023f382600280002413a28002a00023d362a002e00023f3830003200023d3632003400023c3536003800023a333a004000023c3507001c00020a006400f401640000040000000000000000000000000000000000660000000200013004000600012e08000a00012c0c000e00012a10001200012914001600012a18001a00012c1c001e00012922002400012a24002600012c26002800012e28002a00012a2a002c00012c30003200012a3200340001293600380001273a003c000129\",\n        \"mimeType\": \"application/mkcd-song\",\n        \"displayName\": \"Noel Halls\"\n    },\n    \"*\": {\n        \"mimeType\": \"image/x-mkcd-f4\",\n        \"dataEncoding\": \"base64\",\n        \"namespace\": \"myImages\"\n    }\n}",
  "images.g.ts": "// Auto-generated code. Do not edit.\nnamespace myImages {\n\n    helpers._registerFactory(\"image\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"animation\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n\n        }\n        return null;\n    })\n\n    helpers._registerFactory(\"song\", function(name: string) {\n        switch(helpers.stringTrim(name)) {\n            case \"song2\":\n            case \"birthday\":return hex`0078000408060107001c00020a006400f401640000040000000000000000000000000000000000a80000000200012504000600012508000c0001270e001000012514001800012a18001e00012920002200012524002600012528002c0001272e003000012534003800012c38003e00012a40004200012544004600012548004c0001314c005000012e50005200012a52005400012a54005600012956005800012958005a0001275a006200012762006600013068006c0001306e007400012e76007c00012a7e008000012c82008400012a`;\n            case \"song1\":\n            case \"Noel Halls\":return hex`0078000408020202001c00010a006400f40164000004000000000000000000000000000500000077000000040002423c0400080002413a08000c00023f380c001000023d3610001400023c3514001800023d3618001c00023f381c002000023c3522002400023d3624002600023f382600280002413a28002a00023d362a002e00023f3830003200023d3632003400023c3536003800023a333a004000023c3507001c00020a006400f401640000040000000000000000000000000000000000660000000200013004000600012e08000a00012c0c000e00012a10001200012914001600012a18001a00012c1c001e00012922002400012a24002600012c26002800012e28002a00012a2a002c00012c30003200012a3200340001293600380001273a003c000129`;\n        }\n        return null;\n    })\n\n}\n// Auto-generated code. Do not edit.\n",
  "main.blocks": "<xml xmlns=\"https://developers.google.com/blockly/xml\"><block type=\"pxt-on-start\" x=\"0\" y=\"0\"></block></xml>",
  "main.ts": "\n",
  "pxt.json": "{\n    \"name\": \"Untitled - Copy - Copy - Copy\",\n    \"description\": \"\",\n    \"dependencies\": {\n        \"device\": \"*\",\n        \"carnival\": \"github:microsoft/arcade-carnival#v0.0.7\"\n    },\n    \"files\": [\n        \"main.blocks\",\n        \"main.ts\",\n        \"README.md\",\n        \"assets.json\",\n        \"images.g.jres\",\n        \"images.g.ts\"\n    ],\n    \"targetVersions\": {\n        \"branch\": \"v1.11.21\",\n        \"tag\": \"v1.11.21\",\n        \"commits\": \"https://github.com/microsoft/pxt-arcade/commits/5fb4210ecb70e5d405aa1a5701b4408b5bfe9094\",\n        \"target\": \"1.11.21\",\n        \"pxt\": \"8.4.15\"\n    },\n    \"preferredEditor\": \"blocksprj\"\n}\n"
}

```
