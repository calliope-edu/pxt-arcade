# Salva a los dinos bebé
* name: Juegos de Arcade para principiantes
* description: ¡Aprende a crear un juego de recolección en el que una mamá dino está decidida a salvar a sus bebés!
* infoUrl: skillmap/educator-info/dino-map-info
* bannerUrl: /static/skillmap/dino/dino4.gif
* backgroundurl: /static/skillmap/backgrounds/dino-comp.png
* primarycolor: #ff7f41
* secondarycolor: #fff53d
* tertiarycolor: #87f2ff
* completednodecolor: #738472
* highlightcolor: #ffffff
* allowcodecarryover: true
* tags: easy, beginner, tutorials


## save-dinos
* layout: manual

### dino1

* name: Horda de dinos
* type: tutorial
* description: Crea una manada de dinos bebé que corren por las calles de la ciudad.
* url: /skillmap/dino/dino1
* imageUrl: /static/skillmap/dino/dino1.gif
* tags: easy, collector, game
* next: dino2
* position: 0 0


### dino2

* name: ¡Salva a los dinos bebé!
* type: tutorial
* description: Con unos pocos cambios sencillos crearás un juego en el que mamá dino recoge a sus bebés y los lleva a casa.
* url: /skillmap/dino/dino2
* imageUrl: /static/skillmap/dino/dino2.gif
* tags: easy, collector, game, projectiles
* next: dino3
* position: 1 1


### dino3

* name: Esquiva el tráfico
* type: tutorial
* description: ¡Salva a los dinos bebé antes de que los carros se crucen en su camino!
* url: /skillmap/dino/dino3
* imageUrl: /static/skillmap/dino/dino3.gif
* tags: easy, collector, game, collisions
* next: dino4
* position: 2 1


### dino4
* name: ¡Anímalo!
* type: tutorial
* description: ¡Anima a tus personajes y dales vida!
* url: /skillmap/dino/dino4
* imageUrl: /static/skillmap/dino/dino4.gif
* tags: easy, game, animation
* next: beginner-cert-3
* position: 3 1


### beginner-cert-3
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/beginner-cert-03.pdf
* imageUrl: /static/skillmap/certificates/beginner-cert-03.png
* position: 3 2
* actions:
    * map: [Prueba Turkey Day](/skillmap/turkey)
    * editor: [Editar en modo creativo](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/beginner-cert-03.pdf
        * preview: /static/skillmap/certificates/beginner-cert-03.png
    * completion-badge:
        * image: /static/badges/badge-dino.png
        * name: Dino bebé


