# Carreras de camiones monstruo
* name: Carreras de camiones monstruo
* description: Crea un juego de carreras de camiones monstruo con desplazamiento lateral en el que saltas obstáculos y llevas tu camión monstruo hasta la meta.
* infoUrl: skillmap/educator-info/racer-map-info
* backgroundurl: /static/skillmap/backgrounds/racer-comp.gif
* bannerurl: /static/skillmap/racer/racer3.gif

* primarycolor: #fa8033
* secondarycolor: #fdf60c
* tertiarycolor: #020311
* strokecolor: #ffffff
* highlightcolor: #ffffff
* completednodecolor: #504c52

## Monster Racer
* name: Carreras de camiones monstruo
* layout: manual

### racer1
* name: ¡Preparados, listos, ya!
* type: tutorial
* description: Pon en marcha tu camión monstruo e intenta llegar hasta el final de tu cueva.
* url: /skillmap/racer/racer1
* tags: easy, sprites, design
* imageUrl: /static/skillmap/racer/racer1.gif
* next: racer2
* position: 1 -1

### racer2
* name: Por encima y por debajo
* type: tutorial
* description: Programa acciones para que tu camión sobreviva a los fosos y peligros de la cueva.
* url: /skillmap/racer/racer2
* tags: easy, tiles, events
* imageUrl: /static/skillmap/racer/racer2.gif
* next: racer-finish
* position: 2 -1



### racer-finish
* kind: completion
* type: certificate
* imageUrl: /static/skillmap/certificates/racer-cert.png
* url: /static/skillmap/certificates/racer-cert.pdf
* next: racer3
* position: 3 0
* actions:
    * activity: [Completa el nivel opcional](racer3)
    * map: [Prueba Explorador espacial](/skillmap/space)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/racer-cert.pdf
        * preview: /static/skillmap/certificates/racer-cert.png
    * completion-badge:
        * image: /static/badges/badge-racer.png
        * name: Camión monstruo




### racer3
* name: Ve más allá (opcional)
* type: tutorial
* description: Personaliza tu juego y hazlo tuyo añadiendo animaciones y cambiando tu mapa de teselas.
* url: /skillmap/racer/racer3
* tags: easy, enemies, overlap, lives
* imageUrl: /static/skillmap/racer/racer3.gif
* position: 4 0
