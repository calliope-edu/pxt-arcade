# Golpea al topo
* name: Golpea al topo
* description: Crea tu propio juego de feria en el que golpeas topos. Haz doble clic en el primer nivel para empezar.
* infoUrl: skillmap/educator-info/mole-map-info
* bannerUrl: /static/skillmap/mole/mole3.gif
* backgroundurl: /static/skillmap/backgrounds/mole-comp.gif
* primarycolor: #ffffff
* secondarycolor: #fff53d
* tertiarycolor: #82cd54
* completednodecolor: #604c4e
* highlightcolor: #ff0000
* allowcodecarryover: true
* tags: easy, beginner, carnival


## whack-the-mole
* layout: manual


### mole1
* allowcodecarryover: false

* name: Caza de topos
* type: tutorial
* description: Conoce MakeCode Arcade y añade a tu proyecto un objeto de topo travieso.
* tags: easy, sprite, random
* next: mole2
* url: /skillmap/mole/mole1
* imageUrl: /static/skillmap/mole/mole1.gif
* position: -1 1



### mole2
* name: Hora del martillo
* type: tutorial
* description: ¡Añade un mazo de goma para golpear al topo y ganar puntos! ¿Cuántos puntos conseguirás antes de que se acabe el tiempo?
* tags: easy, sprite, overlap, points
* next: mole3
* url: /skillmap/mole/mole2
* imageUrl: /static/skillmap/mole/mole2.gif
* position: 0 1


### mole3
* name: Dale movimiento
* type: tutorial
* description: ¡Termina tu juego con un emocionante sonido de feria y auténticas animaciones fotograma a fotograma!
* tags: easy, clicker, sprite, buttons
* next: mole4
* url: /skillmap/mole/mole3
* imageUrl: /static/skillmap/mole/mole3.gif
* position: 1 1



### mole4
* name: Juega con amigos
* type: tutorial
* description: ¿Quieres jugar con amigos? ¡Con unos pocos cambios sencillos estaréis jugando al pilla-pilla en un momento!
* tags: easy, clicker, multiplayer, buttons
* next: mole-cert
* url: /skillmap/mole/mole4
* imageUrl: /static/skillmap/mole/mole3.gif
* position: 1 0


### mole-cert
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/mole-cert.pdf
* imageUrl: /static/skillmap/certificates/mole-cert.png
* showMultiplayerShare: true
* position: 2 0
* actions:
    * map: [Prueba Globos explosivos](/skillmap/balloon)
    * editor: [Abrir en modo creativo](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/mole-cert.pdf
        * preview: /static/skillmap/certificates/mole-cert.png
    * completion-badge:
        * image: /static/badges/badge-mole.png
        * name: Golpea al topo
