# ¡Día del pavo!
* name: ¡Día del pavo!
* description: ¡Es hora de la gran fuga! Ayuda a tu pavo a liberar a todos sus amigos y a escalar hacia la libertad en este trepidante juego de plataformas. Haz doble clic en el primer nivel para empezar.
* infoUrl: /skillmap/educator-info/turkey-map-info
* backgroundurl: /static/skillmap/backgrounds/turkey-comp.gif
* bannerurl: /static/skillmap/turkey/turkey2.gif
* primarycolor: #cda6cc
* secondarycolor: #ffffff
* tertiarycolor: #baefff
* strokecolor: #fdf60c
* highlightcolor: #fdf60c
* completednodecolor: #003457


## turkey-day
* name: Día del pavo
* layout: manual

### turkey1
* name: Mueve el pavo
* type: tutorial
* description: ¡Crea un pavo y ayúdalo a moverse por el mapa de teselas!
* url: /skillmap/turkey/turkey1
* tags: easy, sprites, tiles
* imageUrl: /static/skillmap/turkey/turkey1.gif
* next: turkey2
* position: 0 -1

### turkey2
* name: Reúne una bandada
* type: tutorial
* description: Escribe el código para que tu pavo libere a sus amigos de sus jaulas. ¡Pero ojo! Pronto tendrás toda una bandada a tu alrededor.
* url: /skillmap/turkey/turkey2
* tags: easy, tiles, events
* imageUrl: /static/skillmap/turkey/turkey2.gif
* next: turkey3
* position: 1 -1

### turkey3
* name: Ganar o perder
* type: tutorial
* description: Pon un temporizador y ponte a prueba: ¡libera a los pavos y escapa del corral lo más rápido posible!
* url: /skillmap/turkey/turkey3
* tags: easy, overlap, timer
* imageUrl: /static/skillmap/turkey/turkey3.gif
* next: turkey-finish
* position: 2 0


### turkey-finish
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/turkey-cert.pdf
* imageUrl: /static/skillmap/certificates/turkey-cert.png
* position: 3 0
* actions:
    * map: [Prueba Burstin' Balloons](/skillmap/balloon)
    * editor: [Modificar este proyecto](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/turkey-cert.pdf
        * preview: /static/skillmap/certificates/turkey-cert.png
    * completion-badge:
        * image: /static/badges/badge-turkey.png
        * name: Día del pavo

