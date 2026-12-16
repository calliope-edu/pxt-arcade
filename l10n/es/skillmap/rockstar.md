# ¡Laberinto de estrella del rock de los 80!
* name: ¡Laberinto de estrella del rock de los 80!
* description: Crea un trepidante juego de laberinto programando a una estrella del rock que se mueve por el abarrotado backstage y recoge todo su equipo antes de que los fans la rodeen.
* infoUrl: skillmap/educator-info/rockstar-map-info
* backgroundurl: /static/skillmap/backgrounds/rockstar-comp.png
* bannerurl: /static/skillmap/rockstar/rockstar2.gif
* primarycolor: #ff93c4
* secondarycolor: #fdf60c
* tertiarycolor: #161112
* strokecolor: #ffffff
* highlightcolor: #ffffff
* completednodecolor: #3b3738

## rockstar
* name: Laberinto de estrella del rock de los 80
* layout: manual

### rockstar1
* name: Atrapada en el backstage
* type: tutorial
* description: Crea una estrella del rock en el backstage después del concierto y no la pierdas de vista mientras recorre el camino.
* url: /skillmap/rockstar/rockstar1
* tags: easy, sprites, tiles
* imageUrl: /static/skillmap/rockstar/rockstar1.gif
* next: rockstar2
* position: 1 -1

### rockstar2
* name: Recoge tu equipo
* type: tutorial
* description: Escribe el código que da puntos a tu estrella del rock por recoger todo su equipo antes de salir de gira.
* url: /skillmap/rockstar/rockstar2
* tags: easy, tiles, events
* imageUrl: /static/skillmap/rockstar/rockstar2.gif
* next: rockstar3
* position: 2 -1

### rockstar3
* name: ¡Esquiva a los fans!
* type: tutorial
* description: Programa unos fans enloquecidos que robarán puntos como recuerdo, ¡a menos que la estrella del rock consiga esquivarlos!
* url: /skillmap/rockstar/rockstar3
* tags: easy, enemies, overlap, lives
* imageUrl: /static/skillmap/rockstar/rockstar3.gif
* next: rockstar-finish
* position: 3 0


### rockstar-finish
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/rockstar-cert.pdf
* imageUrl: /static/skillmap/certificates/rockstar-cert.png
* position: 4 0
* actions:
    * map: [Prueba nuestro Explorador espacial](/skillmap/space)
    * editor: [Modifica tu proyecto](/)
* rewards:
    * certificate: /static/skillmap/certificates/rockstar-cert.pdf
    * completion-badge: /static/badges/badge-rockstar.png

