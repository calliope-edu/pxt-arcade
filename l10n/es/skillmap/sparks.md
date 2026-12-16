# Chispas al vuelo
* name: Chispas al vuelo
* description: Ambientado en el Israel prehistórico, este tutorial te ayudará a crear un juego en el que tienes que encender un fuego para mantenerte caliente. Pero ¡cuidado! No es tan fácil como parece.  Haz doble clic en el primer nivel para empezar.
* infoUrl: skillmap/educator-info/spark-map-info
* bannerUrl: /static/skillmap/sparks/campfire.gif
* backgroundurl: /static/skillmap/backgrounds/sparks-comp.png
* primarycolor: #bebebe
* secondarycolor: #ffb200
* tertiarycolor: #0d1a36
* completednodecolor: #5f282a
* highlightcolor: #ffff00
* allowcodecarryover: true
* tags: prehistoric, educational, clicker


## sparks-flying
* layout: manual


### sparks1
* allowcodecarryover: false
* name: Un montón de palos
* type: tutorial
* description: Aprende a usar MakeCode Arcade y añade una hoguera clásica en el centro de tu juego de clics.
* tags: easy, sprite, effects, events
* next: sparks2
* url: /skillmap/sparks/sparks1
* imageUrl: /static/skillmap/sparks/sparks1.gif
* position: 0 -2



### sparks2
* name: Unas veces se gana, otras se pierde
* type: tutorial
* description: Añade código para que se pueda ganar o perder en tu increíble juego de clics.
* tags: easy, events, win, loss
* next: sparks-cert
* url: /skillmap/sparks/sparks2
* imageUrl: /static/skillmap/sparks/sparks2.gif
* position: 1 -2

<!--
### sparks3
* name: ¡A animar!
* type: tutorial
* description: ¡Termina tu juego añadiendo un emocionante sonido de feria y auténticas animaciones fotograma a fotograma!
* tags: easy, clicker, sprite, buttons
* next: sparks4
* url: /skillmap/sparks/sparks3
* imageUrl: /static/skillmap/sparks/sparks3.gif
* position: 1 1



### sparks4
* name: Juega con amigos
* type: tutorial
* description: ¿Quieres jugar con amigos? ¡Con unos pocos cambios sencillos estaréis jugando a pillar en un momento!
* tags: easy, clicker, multiplayer, buttons
* next: sparks-cert
* url: /skillmap/sparks/sparks4
* imageUrl: /static/skillmap/sparks/sparks3.gif
* position: 1 0
-->

### sparks-cert
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/sparks-cert.pdf
* imageUrl: /static/skillmap/certificates/sparks-cert.png
* showMultiplayerShare: false
* position: 2 -2
* actions:
    * map: [Prueba Globos explosivos](/skillmap/balloon)
    * editor: [Abrir en modo creativo](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/sparks-cert.pdf
        * preview: /static/skillmap/certificates/sparks-cert.png
    * completion-badge:
        * image: /static/badges/badge-sparks.png
        * name: Chispas al vuelo
