# Chapuzón de tiburón
* name: Chapuzón de tiburón
* description: ¡Las profundidades del mar son un lugar fascinante! Este mapa de habilidades te guiará por el océano como un tiburón en busca de comida.
* infoUrl: skillmap/educator-info/simple-shark-map-info
* backgroundurl: /static/skillmap/backgrounds/shark-attack-bg.png
* bannerurl: /static/skillmap/shark/shark4a.gif
* primarycolor: #ff93c4
* secondarycolor: #87f2ff
* tertiarycolor: #001538
* strokecolor: #5c406c
* highlightcolor: #fff609
* completednodecolor: #473c4d


## shark
* name: Chapuzón de tiburón
* layout: manual

### shark1
* name: Nadando con tiburones
* type: tutorial
* description: Primero pondremos un tiburón en el inmenso océano y luego haremos que se mueva.
* url: /skillmap/shark/shark1-simple
* tags: easy, sprites, projectiles
* imageUrl: /static/skillmap/shark/shark1-simple.gif
* next: shark2
* position: 0 0



### shark2
* name: Comida, no amigos
* type: tutorial
* description: ¡Un tiburón tiene que comer! Aprende a hacer que aparezcan peces por todo el océano.
* url: /skillmap/shark/shark2-simple
* tags: easy, spawn, sprites
* imageUrl: /static/skillmap/shark/shark2.gif
* next: shark3
* position: 1 0


### shark3
* name: ¡A comer!
* type: tutorial
* description: ¡Suma puntos por cada pez que atrapes en 15 segundos!
* url: /skillmap/shark/shark3-simple
* tags: easy, enemies, overlaps
* imageUrl: /static/skillmap/shark/shark3.gif
* next: shark4
* position: 1 1


### shark4

* name: Bajo el mar
* type: tutorial
* description: Decora el entorno de tu tiburón con un fondo marino y algas.
* url: /skillmap/shark/shark4-simple
* tags: easy, background, decorations
* imageUrl: /static/skillmap/shark/shark4.gif
* next: shark4a
* position: 2 1

### shark4a

* name: ¡A animar!
* type: tutorial
* description: Da vida a tu juego con animaciones personalizadas para tus personajes.
* url: /skillmap/shark/shark4a-simple
* tags: easy, animations
* imageUrl: /static/skillmap/shark/shark4a-simple.gif
* next: shark-finish
* position: 2 0


### shark-finish
* kind: completion
* type: certificate
* imageUrl: /static/skillmap/certificates/shark-cert.png
* url: /static/skillmap/certificates/shark-cert.pdf
* position: 3 0
* actions:
    * map: [Prueba Juego de saltos en la jungla](/skillmap/jungle)
    * editor: [Editar con la caja de herramientas completa](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/shark-cert.pdf
        * preview: /static/skillmap/certificates/shark-cert.png
    * completion-badge:
        * image: /static/badges/badge-shark.png
        * name: Chapuzón de tiburón

