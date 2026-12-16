# Espectáculo de talentos
* name: Espectáculo de talentos
* description: Aprende a crear un juego de clics y gana puntos a toda velocidad mientras aplaudes a los animales con más talento.
* infoUrl: skillmap/educator-info/star-map-info
* bannerUrl: /static/skillmap/star/star4-trimmed.gif
* backgroundurl: /static/skillmap/backgrounds/star-comp.png
* primarycolor: #ff7f41
* secondarycolor: #fff53d
* tertiarycolor: #17001d
* completednodecolor: #4d3740
* highlightcolor: #ffffff
* allowcodecarryover: true
* tags: easy, beginner, tutorials


## talent-show
* layout: manual


### star-activity1
* allowcodecarryover: false

* name: Bienvenido al espectáculo
* type: tutorial
* description: ¡Crea un sencillo juego de clics de talentos con tus animales favoritos como estrellas!
* tags: easy, clicker, points
* next: star-activity2
* url: /skillmap/star/star1
* imageUrl: /static/skillmap/star/star1-trimmed.gif
* position: 0 0



### star-activity2
* name: Al público
* type: tutorial
* description: ¡Añade un público que aplauda cuando hagas clic!
* tags: easy, clicker, game, events
* next: star-activity3
* url: /skillmap/star/star2
* imageUrl: /static/skillmap/star/star2-trimmed.gif
* position: 1 0


### star-activity3
* name: La mayor estrella
* type: tutorial
* description: ¡Haz que llueva una lluvia de estrellas con cada clic!
* tags: easy, clicker, projectiles
* next: star-activity4
* url: /skillmap/star/star3
* imageUrl: /static/skillmap/star/star3-trimmed.gif
* position: 1 -1


### star-activity4
* name: Rosas para las estrellas
* type: tutorial
* description: ¡Lanza estrellas y rosas al escenario mientras aprendes sobre los arreglos!
* tags: easy, clicker, projectiles, arrays
* next: star-cert
* url: /skillmap/star/star4
* imageUrl: /static/skillmap/star/star4-trimmed.gif
* position: 2 -1


### star-cert
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/star-cert.pdf
* imageUrl: /static/skillmap/certificates/star-cert.png
* position: 3 -1
* actions:
    * map: [Prueba Mamá Dino](/skillmap/dino)
    * editor: [Editar en modo libre](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/star-cert.pdf
        * preview: /static/skillmap/certificates/star-cert.png
    * completion-badge:
        * image: /static/badges/badge-star.png
        * name: Estrella del escenario



