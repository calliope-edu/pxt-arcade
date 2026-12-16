# Globos explosivos
* name: Globos explosivos
* description: Crea un sencillo juego de feria en el que haces clic muy rápido para reventar un globo antes de que se acabe el tiempo.
* infoUrl: skillmap/educator-info/balloon-map-info
* bannerUrl: /static/skillmap/balloon/balloon3.gif
* backgroundurl: /static/skillmap/backgrounds/mouse-comp.gif
* primarycolor: #ffffff
* secondarycolor: #fff53d
* tertiarycolor: #96ecfd
* completednodecolor: #4a8397
* highlightcolor: #ff0000
* allowcodecarryover: true
* tags: easy, beginner, carnival


## burstin-balloons
* layout: manual


### balloon1
* allowcodecarryover: false

* name: Crea un juego de clics
* type: tutorial
* description: Conoce MakeCode Arcade y crea un sencillo juego de clics.
* tags: easy, intro, points, clicker
* next: balloon2
* url: /skillmap/balloon/balloon1
* imageUrl: /static/skillmap/balloon/balloon1.gif
* position: -1 2



### balloon2
* name: Revienta el globo
* type: tutorial
* description: ¡Añade un globo que se infla con cada clic! Te sorprenderá lo grande que se pone antes de que se acabe el tiempo. Haz doble clic en el primer nivel para empezar.
* tags: easy, clicker, sprite, events
* next: balloon3
* url: /skillmap/balloon/balloon2
* imageUrl: /static/skillmap/balloon/balloon2.gif
* position: 0 2


### balloon3
* name: ¡Ínflalo!
* type: tutorial
* description: ¡Añade un personaje de feria que infle tu globo! ¿Podrás ganarle al reloj?
* tags: easy, clicker, sprite, buttons
* next: balloon4
* url: /skillmap/balloon/balloon3
* imageUrl: /static/skillmap/balloon/balloon3.gif
* position: 1 2



### balloon4
* name: Fiesta para dos
* type: tutorial
* description: ¡Quita el temporizador y añade un segundo jugador para una auténtica competición!
* tags: easy, clicker, sprite, buttons, multiplayer
* next: balloon-cert
* url: /skillmap/balloon/balloon4
* imageUrl: /static/skillmap/balloon/balloon4.gif
* position: 2 2


### balloon-cert
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/balloon-cert.pdf
* imageUrl: /static/skillmap/certificates/balloon-cert.png
* showMultiplayerShare: true
* position: 2 3
* actions:
    * map: [Prueba Golpea al topo](/skillmap/mole)
    * editor: [Abrir en modo creativo](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/balloon-cert.pdf
        * preview: /static/skillmap/certificates/balloon-cert.png
    * completion-badge:
        * image: /static/badges/badge-balloon.png
        * name: Carrera de globos




