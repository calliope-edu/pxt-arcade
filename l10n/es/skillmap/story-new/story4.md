# La historia más corta
### @explicitHints true


## {Introducción @showdialog}

Vamos a usar lo que has aprendido para crear una historia corta que puedas compartir con tu familia y tus amigos.

![Aquí está la historia](/static/skillmap/story/story4.gif "Ejemplo de una página de nuestra historia." )


## {Paso 2}

Antes de empezar esta lección, necesitas una historia que quieras contar.

Puedes inventarte una o usar esta:

[**_Haz clic aquí para copiar frases de nuestra historia._**](#doc:/skillmap/story/story-example "Copia aquí frases de nuestra historia.")





## {Paso 3}


¿Tienes tu historia?

**¡Diseña tu primera página!**  <br/>
📚 📖 📚

---

- :tree:  Coge de ``||scene:Escenario||``
```block
scene.setBackgroundImage(img`.`)
```
y colócalo en el contenedor **vacío**<br/>
``||loops(noclick):al iniciar||`` <br/>
que ya está en el área de trabajo.


- :paint brush:  **Haz clic en el recuadro de imagen vacío** para dibujar la primera imagen de tu historia.

💡 _¿No se te ocurre ninguna historia? Puedes usar uno de nuestros fondos._


#### ~ tutorialhint

```blocks
// @highlight
scene.setBackgroundImage(img`
9 9 9 9
9 9 9 9
7 7 7 7
`)
```




## {Paso 4}

**Mira la pantalla del juego.**

- :binoculars: ¿Cómo se ve tu fondo? ¿Dónde quieres poner el texto? ¿Arriba? ¿En el centro? ¿Abajo?




## {Paso 5}

**✨ Genial ✨**

Dale tiempo al lector para disfrutar de tu imagen antes de taparla con texto.

- :redo:  Arrastra desde ``||loops: Bucles||``
```block
pause(1000)
```
hasta **el final** del contenedor <br/>
``||loops(noclick):al iniciar||``<br/>
que ya está en el área de trabajo.


- :mouse pointer:  Este bloque de pausa detiene el programa 1 segundo (1000 ms) antes de seguir con la siguiente línea. Si quieres más tiempo, puedes poner un número más grande.

#### ~ tutorialhint

```blocks
scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
// @highlight
pause(1000)

```

## {Paso 6}

Añade tu primera página de texto.

---


- :circle:  Arrastra desde ``||game:Juego||``
```block
game.showLongText("Once upon a time...", DialogLayout.Bottom)
```
hasta **el final** del contenedor <br/>
``||loops(noclick):al iniciar||``<br/>
que ya está en el área de trabajo.


- :mouse pointer: Cambia el texto por la primera línea de tu historia. También puedes cambiar la posición del texto de ``||game(noclick):abajo||`` a otra zona de la pantalla.


💡 _¿Descubriste en otro nivel otra forma de añadir texto que te guste más? ¡Pues úsala!_




#### ~ tutorialhint

```blocks
scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
pause(1000)
//@highlight
game.showLongText("Once upon a time...", DialogLayout.Bottom)
```


## {Paso 7}

**¡Haz otra página!**

Añade otro grupo de bloques con una imagen nueva y una nueva línea de tu historia.

---

- :mouse pointer:  Sigue añadiendo grupos de bloques hasta llegar al final.
```block
scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
pause(1000)
game.showLongText("Next door...", DialogLayout.Bottom)
```

💡 _No hace falta añadir los bloques siempre en el mismo orden. ¿Quieres mostrar algunas imágenes sin texto? ¿O cambiar el texto sin cambiar la imagen? ¡Prueba lo que más te guste!_


#### ~ tutorialhint

```blocks
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(1000)
    game.showLongText("Once upon a time, there was a lizard who lived beneath a toadstool.", DialogLayout.Bottom)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(1000)
    game.showLongText("Next door, there lived a butterfly on a daisy.", DialogLayout.Bottom)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(1000)
    game.showLongText("Every day, the butterfly would sweep past and taunt the lizard from the sky.", DialogLayout.Bottom)
    game.showLongText("\"Ha ha!\" He would say. \"Your house doesn't smell as good as mine.\"", DialogLayout.Bottom)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(1000)
    game.showLongText("Finally, one day, the lizard decided to find a daisy of her own.", DialogLayout.Bottom)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(2000)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(2000)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(2000)
    game.showLongText("She tried and tried, but she just couldn't get comfortable.", DialogLayout.Bottom)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(1000)
    game.showLongText("No matter what she did, the fragrant flower didn't make her happy.", DialogLayout.Bottom)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    pause(1000)
    game.showLongText("The next day, the lizard moved back to her toadstool and lived happily ever after.", DialogLayout.Bottom)
    })
```


## {Paso 8}

**Mira lo que tienes.**

- :binoculars: No olvides ir pasando por tu historia mientras la construyes para comprobar que el ritmo es el adecuado.




## {Paso 9}

**¿Quieres más acción?**<br/>
🎥 🎥 🎥

Con lo que aprendiste en el nivel anterior, puedes añadir sprites a tu historia.

---

- :paper plane:  Coge de ``||sprites:Objetos||``
```block
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    `, SpriteKind.Player)
```
y colócalo en el contenedor <br/>
``||loops(noclick):al iniciar||``<br/>
en el lugar que mejor encaje con tu historia.


- :mouse pointer: Elige tu sprite y luego busca en la categoría ``||sprites:Objetos||`` más bloques con los que
puedas colocar o mover tu sprite exactamente donde quieras.




#### ~ tutorialhint

```blocks
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
    //@highlight
   let miSprite = sprites.create(img`
    ........................
    ............cc..........
    ............ccc.........
    ........ccc.ccccccc.....
    ........ccccc555555cc...
    ........ccb5555555555c..
    .....ccc.b55555ff15555c.
    .....cccb5555555ff55555c
    ......cb555555555555d55c
    ....c.b555555555bb55555c
    ....ccb555ddd5555b13bbc.
    ....ccd55ddddd555b3335c.
    .....cdd5ddddddd55b335c.
    ...c.bddddb555bbbd555c..
    ...ccdddddb555555bccc...
    ..cccddddddcc5555bcc....
    .cdccddddddddbcccbcccc..
    .cddbdddddddddbbbbc55c..
    .cdddddddddd55dbbbc5c...
    .cbddddbbbbd55ddbccc....
    ..cbdddbbbbd555dccc.....
    ...cccbbbbbbddd555c.....
    .....ccccccbd55555c.....
    ...........cc5555c......
    `, SpriteKind.Player)
    //@highlight
miSprite.setPosition(80, 90)
    pause(1000)
    game.showLongText("...happily ever after", DialogLayout.Bottom)

```




## {Paso 10}

**👏 Y vivieron felices ... 👏**

¿Quieres terminar tu historia con algo especial?

---

- :tree:  Coge de ``||scene:Escenario||``
```block
effects.confetti.startScreenEffect()
```
y colócalo **al final** del contenedor <br/>
``||loops(noclick):al iniciar||``<br/>
que ya está en el área de trabajo.


- :mouse pointer:  ¡Cambia **confeti** por lo que mejor encaje con tu historia!


#### ~ tutorialhint

```blocks
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
   let miSprite = sprites.create(img`
    ........................
    ............cc..........
    ............ccc.........
    ........ccc.ccccccc.....
    ........ccccc555555cc...
    ........ccb5555555555c..
    .....ccc.b55555ff15555c.
    .....cccb5555555ff55555c
    ......cb555555555555d55c
    ....c.b555555555bb55555c
    ....ccb555ddd5555b13bbc.
    ....ccd55ddddd555b3335c.
    .....cdd5ddddddd55b335c.
    ...c.bddddb555bbbd555c..
    ...ccdddddb555555bccc...
    ..cccddddddcc5555bcc....
    .cdccddddddddbcccbcccc..
    .cddbdddddddddbbbbc55c..
    .cdddddddddd55dbbbc5c...
    .cbddddbbbbd55ddbccc....
    ..cbdddbbbbd555dccc.....
    ...cccbbbbbbddd555c.....
    .....ccccccbd55555c.....
    ...........cc5555c......
    `, SpriteKind.Player)
miSprite.setPosition(80, 90)
    pause(1000)
    game.showLongText("...happily ever after", DialogLayout.Bottom)
    //@highlight
    effects.bubbles.startScreenEffect()

```


## {Paso 10}

**🎹 Efectos de sonido 🎹**

¿Necesita tu historia una banda sonora?

---

- :mouse pointer:  Coge de ``||music:Música||`` cualquier bloque <br/>
``||music: reproducir [ ]||`` <br/>
y añádelo a tu proyecto.


- :mouse pointer:  Prueba qué sonidos pones y dónde para que tengan el mayor efecto.

#### ~ tutorialhint

```blocks
    //@highlight
    music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
    scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
   let miSprite = sprites.create(img`
    ........................
    ............cc..........
    ............ccc.........
    ........ccc.ccccccc.....
    ........ccccc555555cc...
    ........ccb5555555555c..
    .....ccc.b55555ff15555c.
    .....cccb5555555ff55555c
    ......cb555555555555d55c
    ....c.b555555555bb55555c
    ....ccb555ddd5555b13bbc.
    ....ccd55ddddd555b3335c.
    .....cdd5ddddddd55b335c.
    ...c.bddddb555bbbd555c..
    ...ccdddddb555555bccc...
    ..cccddddddcc5555bcc....
    .cdccddddddddbcccbcccc..
    .cddbdddddddddbbbbc55c..
    .cdddddddddd55dbbbc5c...
    .cbddddbbbbd55ddbccc....
    ..cbdddbbbbd555dccc.....
    ...cccbbbbbbddd555c.....
    .....ccccccbd55555c.....
    ...........cc5555c......
    `, SpriteKind.Player)
miSprite.setPosition(80, 90)
    pause(1000)
    game.showLongText("...happily ever after", DialogLayout.Bottom)
    effects.bubbles.startScreenEffect()
})
```


## {Terminado}

**🤣 Enhorabuena 🤣**

¡Has escrito una historia de la que puedes estar orgulloso!


~hint ¿Cómo comparto mi historia?💡

---

**¿Quieres compartir tu proyecto?**

Haz clic en "Listo" para volver al mapa de habilidades y busca el botón de compartir abajo a la derecha.

![Comparte tu tarjeta](/static/skillmap/assets/share.gif )

hint~


Cuando termines de leer tu historia, haz clic en **Listo** para volver a la página principal. ¡Allí podrás compartirla con todas las personas que conoces!

```blockconfig.global
pause(1000)
let miSprite: Sprite = null
carnival.addLabelTo(" ", carnival.Areas.Top)
game.showLongText("Once upon a time...", DialogLayout.Bottom)
music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.InBackground)
miSprite.setFlag(SpriteFlag.StayInScreen, true)

```

```package
carnival=github:microsoft/arcade-carnival#v0.0.7
arcade-storytelling=github:microsoft/arcade-storytelling/
arcade-animations=github:microsoft/arcade-character-animations
short-story-assets-2=github:kiki-lee/short-story-assets-2#v0.0.5
short-story-assets-1=github:kiki-lee/short-story-assets-1#v0.0.6
```

```ghost
music.stopAllSounds()
scene.setBackgroundColor(1)
pauseUntil(() => controller.anyButton.isPressed())
scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
pause(1000)
game.showLongText("Once upon a time", DialogLayout.Bottom)
scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
pause(1000)
game.showLongText("Finally, one day, the lizard decided to find a daisy of her own.", DialogLayout.Bottom)
scene.setBackgroundImage(img`
9 9 9 9 
9 9 9 9 
7 7 7 7 
`)
music.play(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
music.play(music.createSong(hexhex`00780004080200`), music.PlaybackMode.InBackground)
let miSprite = sprites.create(img`.`, SpriteKind.Player)
story.printText(":)", 0, 0)
story.startCutscene(function () {
    story.spriteSayText(miSprite, ":)")
})
story.setPagePauseLength(1000, 1000)
story.printCharacterText("")
story.setSoundEnabled(false)
miSprite.sayText(" ")
game.splash("")
game.showLongText("", DialogLayout.Bottom)
carnival.addLabelTo("Whack-the-Mole", carnival.Areas.Top)
miSprite.setPosition(0, 0)
story.cancelCurrentCutscene()
story.cancelSpriteMovement(miSprite)
story.spriteMoveToLocation(miSprite, 0, 0, 100)
music.setVolume(20)
    music.play(music.createSong(hex`00780004080200`), music.PlaybackMode.UntilDone)
    music.play(music.stringPlayable("- - - - - - - - ", 120), music.PlaybackMode.UntilDone)
    music.play(music.melodyPlayable(music.baDing), music.PlaybackMode.UntilDone)
    music.play(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear), music.PlaybackMode.UntilDone)
    music.stopAllSounds()
    animation.runImageAnimation(
miSprite,
[img`.`],
100,
true
)

characterAnimations.loopFrames(
miSprite,
[img`.`],
500,
characterAnimations.rule(Predicate.NotMoving)
)

miSprite.startEffect(effects.spray)
miSprite.setImage(img`.`)
scene.cameraShake(4, 500)
miSprite.setVelocity(-20, 0)
miSprite.x = 0
miSprite.setFlag(SpriteFlag.StayInScreen, false)
```
