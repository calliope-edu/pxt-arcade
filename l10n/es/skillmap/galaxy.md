# Salva la galaxia
* name: Salva la galaxia
* description: Crea un juego al estilo Galaga con esta breve serie de tutoriales. Crearás un cohete que envía información a satélites, esquivarás asteroides, harás animaciones geniales ¡y MUCHO MÁS!  ¿A qué esperas?  ¡Haz doble clic en el primer nivel para empezar!
* infoUrl: skillmap/educator-info/galaxy-map-info
* bannerUrl: /static/skillmap/galaxy/galaxy3.gif
* backgroundurl: /static/skillmap/backgrounds/galaxy-comp1.png
* primarycolor: #ffa000
* secondarycolor: #ff07d9
* tertiarycolor: #001122
* highlightcolor: #ffffff
* completednodecolor: #31125d
* tags: space, projectiles
* alternatesources: github:https://github.com/microsoft/pxt-skillmap-sample/skillmap.md


## galaxy
* name: Salva la galaxia
* layout: manual

### galaxy1
* name: Prepara tu nave
* type: tutorial
* description: ¡Prepara tu nave espacial para la aventura!
* tags: easy, sprites, scroller
* next: galaxy2
* url: /skillmap/galaxy/galaxy1
* imageUrl: /static/skillmap/galaxy/galaxy1.gif
* position: 0 1

### galaxy2
* name: ¡La comunicación lo es todo!
* type: tutorial
* description: Equipa tu nave con proyectiles para actualizar satélites.
* tags: easy, projectiles, kinds, overlaps
* next: galaxy3
* url: /skillmap/galaxy/galaxy2
* imageUrl: /static/skillmap/galaxy/galaxy2.gif
* position: 0 3

### galaxy3
* name: Ahora se pone peligroso
* description: ¡Transmite toda la información que tienes que enviar, pero que no te den los asteroides!
* type: tutorial
* tags: intermediate, collisions, kinds, animations
* next: galaxy-cert-1
* url: /skillmap/galaxy/galaxy3
* imageUrl: /static/skillmap/galaxy/galaxy3.gif
* position: 4 3



### galaxy-cert-1
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* imageUrl: /static/skillmap/certificates/galaxy-cert.png
* url: /static/skillmap/certificates/galaxy-cert.pdf
* position: 4 1
* actions:
    * map: [Prueba el laberinto rockero de los 80](/skillmap/rockstar)
    * map: [Prueba Salto en la jungla](/skillmap/jungle)
    * editor: [Remodelar el proyecto](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/galaxy-cert.pdf
        * preview:  /static/skillmap/certificates/galaxy-cert.png
    * completion-badge:
        * image: /static/badges/badge-galaxy.png
        * name: Salva la galaxia