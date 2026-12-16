# Aventura de texto
* name: Programa una aventura
* description: ¡Programa tu propia aventura de texto, con su propia melodía principal!
* infoUrl: skillmap/educator-info/adventure-info
* bannerUrl: /static/skillmap/adventure/adventure3.gif
* backgroundurl: /static/skillmap/backgrounds/adventure-comp.png
* primarycolor: #faeece
* secondarycolor: #8c281d
* tertiarycolor: #004b87
* completednodecolor: #202c1b
* highlightcolor: #ffffff
* allowcodecarryover: true
* tags: creative, intermediate, conditionals


## adventure
* layout: manual


### adventure1
* allowcodecarryover: false

* name: Empieza tu viaje
* type: tutorial
* description: ¡Crea una aventura de texto con condicionales!
* tags: conditionals, text
* next: adventure2
* url: /skillmap/adventure/adventure1
* imageUrl: /static/skillmap/adventure/adventure1.gif
* position: 0 -2



### adventure2
* name: Hazlo espectacular
* type: tutorial
* description: ¡Crea tu propia música e imágenes para que tu aventura sea aún mejor!
* tags: music, functions
* next: adventure3
* url: /skillmap/adventure/adventure2
* imageUrl: /static/skillmap/adventure/adventure2.gif
* position: 1 -2


### adventure3
* name: Vidas y oro
* type: tutorial
* description: ¡Termina tu juego añadiendo más misiones, con peligros y recompensas!
* tags: lives, score, functions
* next: adventure-cert
* url: /skillmap/adventure/adventure3
* imageUrl: /static/skillmap/adventure/adventure3.gif
* position: 1 -1




### adventure-cert
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/adventure-cert.pdf
* imageUrl: /static/skillmap/certificates/adventure-cert.png
* showMultiplayerShare: false
* position: 2 -1
* actions:
    * map: [Prueba Explota globos](/skillmap/balloon)
    * editor: [Abrir en modo creativo](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/adventure-cert.pdf
        * preview: /static/skillmap/certificates/adventure-cert.png
    * completion-badge:
        * image: /static/badges/badge-adventure.png
        * name: Aventura de código
