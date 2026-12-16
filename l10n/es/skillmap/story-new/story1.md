# Tarjeta de felicitación
### @explicitHints true


## {Introducción @showdialog}

¡Con estos pasos rápidos diseñarás tarjetas de felicitación para compartir con tus amigos y tu familia!

![Saludos](/static/skillmap/story/story1.gif "¡Feliz cumpleaños!" )



## {Paso 2}

**Pon el fondo**

---

- :tree:  Coge de la categoría ``||scene:Escenario||`` de la caja de herramientas
```block
scene.setBackgroundImage(img`.`)
```
y arrástralo al bloque vacío<br/>
``||loops(noclick):al iniciar||``<br/>
del área de trabajo.

~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![La galería de fondos](/static/skillmap/story/choose-bg.gif "Cambiar entre editor y galería" )
hint~

<br/><br/>

- :right arrow: Haz clic en **Siguiente** para pasar al siguiente paso.


#### ~ tutorialhint

```blocks
//@highlight
scene.setBackgroundImage(img`.`)
```




## {Paso 3}


- :paint brush:  Haz clic en el cuadrado gris vacío de
```block
scene.setBackgroundImage(img`.`)
```
para abrir el **editor de imágenes**. <br/><br/>
Puedes dibujar tu propio fondo o elegir uno de la **Galería**.
![Aquí está la galería](/static/skillmap/assets/gallery.png "Puedes cambiar a la galería o pintar tu propia imagen." )


~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![La galería de fondos](/static/skillmap/story/story-bg-select.gif "Cambiar entre editor y galería" )
hint~


#### ~ tutorialhint

```blocks
//@highlight
scene.setBackgroundImage(storySprites.halloween)
```





## {Paso 4}

**Mira tu tarjeta.**

- :binoculars: Mira la ventana del juego. <br/><br/>
¿Ves el fondo que has elegido?




## {Paso 5}

**Añade un saludo cariñoso**<br/>
💛 💛 💛

---

- :ticket:  Arrastra desde la categoría ``||carnival:Carnival||``
```block
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top)
```
hasta **el final** del bloque<br/>
``||loops(noclick):al iniciar||``,<br/>
que ya está en el área de trabajo.


- :mouse pointer: Cambia el mensaje como quieras.


~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![La galería de fondos](/static/skillmap/story/step5.gif "Cambiar entre editor y galería" )
hint~



#### ~ tutorialhint

```blocks
scene.setBackgroundImage(storySprites.halloween)
//@highlight
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top)

```





## {Paso 6}

**Cambia el color del texto**<br/>
🎨 🎨 🎨

---

- :mouse pointer: Si quieres cambiar el color de tu texto, haz clic en el signo más (+) de
```block
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top)
```
y elige un color que te guste.


~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![Haz clic en el más para elegir un color](/static/skillmap/story/step6.gif "Elige un color" )
hint~



#### ~ tutorialhint

```blocks
scene.setBackgroundImage(storySprites.halloween)
//@highlight
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top, 1)

```



## {Paso 7}

**Hora de brillar**<br/>
🎉🎉🎉

---

- :tree:  Abre la categoría ``||scene:Escenario||`` y arrastra
```block
effects.confetti.startScreenEffect()
```
hasta **el final** del bloque<br/>
``||loops(noclick):al iniciar||``,<br/>
que ya está en el área de trabajo.


- :mouse pointer: Cambia el efecto como quieras.

~hint Haz clic aquí para ver cómo se hace 🕵🏽

---

![Añade un efecto de la categoría Escenario](/static/skillmap/story/step7.gif "Elige un efecto" )
hint~

#### ~ tutorialhint

```blocks
scene.setBackgroundImage(storySprites.halloween)
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top)
//@highlight
effects.confetti.startScreenEffect()

```




## {Paso 8}

**¡Mira tu obra!**

- :binoculars: Mira la ventana del juego. ¿La tarjeta se ve como tú quieres?  <br/><br/>
Puedes seguir cambiándola hasta que te guste.





## {Terminado}

**¡Enhorabuena, tu tarjeta de felicitación está lista!**<br/>
🥳 🥳 🥳



~hint ¿Cómo comparto mi tarjeta?💡

---

**¿Quieres compartir tu proyecto?**

Haz clic en «Listo» para volver al mapa de habilidades. Abajo a la derecha encontrarás el botón para compartir.

![Comparte tu tarjeta](/static/skillmap/assets/share.gif )

hint~



Haz clic en **Listo** para volver al mapa de habilidades. Allí puedes seguir y diseñar una tarjeta todavía más completa.



```blockconfig.global
carnival.addLabelTo("You Are Awesome", carnival.Areas.Top)
```



```package
carnival=github:microsoft/arcade-carnival#v0.0.7
```


```ghost
scene.setBackgroundColor(1)
scene.setBackgroundImage(img`.`)
effects.confetti.startScreenEffect()
carnival.addLabelTo("You Are Awesome", carnival.Areas.Bottom)
music.startSong(assets.song`birthday`, false)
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
