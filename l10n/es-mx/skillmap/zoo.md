# ¡Aventura en el zoo!
* name: ¡Aventura en el zoo!
* description: ¿Alguna vez te has preguntado qué hace falta para ser cuidador de zoo? La respuesta te sorprenderá...
* infoUrl: skillmap/educator-info/zookeeper-map-info
* bannerurl: /static/skillmap/zoo/zoo-welcome.png
* backgroundurl: /static/skillmap/backgrounds/zookeeper-bg.png
* primarycolor: #2EA9B0
* secondarycolor: #fff609
* tertiarycolor: #78DC52
* highlightcolor: #FFFFFF
* completednodecolor: #c1aba3
* tags: easy, entertainment

## zookeeper
* name: Formación de cuidador de zoo
* layout: manual

### zoo-activity1
* allowcodecarryover: false
* name: Primer día
* type: tutorial
* next: zoo-activity2, zoo-activity2-2
* description: Empieza tu nuevo trabajo como cuidador de zoo. ¿Qué podría salir mal?
* url: /skillmap/zoo/zoo1
* imageurl: /static/skillmap/zoo/zoo1.gif
* tags: easy, sprite edit, controller, camera
* position: 0 0

### zoo-activity2
* allowcodecarryover: false
* name: En tierra
* type: tutorial
* description: ¡Prepara un recinto! Vamos a pasear hasta los mamíferos y a diseñar tu primer recinto.
* url: /skillmap/zoo/zoo2
* imageurl: /static/skillmap/zoo/zoo2.gif
* tags: easy, movement, random
* next: zoo-activity3
* position: 1 0

### zoo-activity2-2
* allowcodecarryover: false
* name: En el mar
* type: tutorial
* description: ¡Al acuario! Vamos a los tanques marinos a diseñar algunos animales del mar.
* url: /skillmap/zoo/zoo2a
* imageurl: /static/skillmap/zoo/zoo2a.gif
* tags: easy, movement, random
* next: zoo-activity3
* position: 1 1
* edges: 2 1, 2 0

### zoo-activity3
* allowcodecarryover: false
* name: Pingüinos
* type: tutorial
* description: ¡Caos de pingüinos! ¿Puedes volver a atrapar a los animales antes de seguir con tu día?
* url: /skillmap/zoo/zoo3
* imageurl: /static/skillmap/zoo/zoo3.gif
* tags: easy, positioning, debugging
* next: zoo-activity4
* position: 2 0

### zoo-activity4
* allowcodecarryover: false
* name: Alimenta al panda
* type: tutorial
* description: ¡Hora de comer! Toma tu cubo de bambú y ve al recinto del panda.
* url: /skillmap/zoo/zoo4
* imageurl: /static/skillmap/zoo/zoo4.gif
* tags: easy, overlaps, events
* next: zoo-activity5
* position: 3 0

### zoo-activity5
* allowcodecarryover: false
* name: Eclosión de codornices
* type: tutorial
* description: ¡Codornices! ¡Por todas partes! ¡Atrapa a las aves veloces con código!
* url: /skillmap/zoo/zoo5
* imageurl: /static/skillmap/zoo/zoo5.gif
* tags: intermediate, overlaps, destroy
* next: zoo-complete
* position: 4 0

### zoo-complete
* allowcodecarryover: false
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/zookeeper-license.pdf
* imageurl: /static/skillmap/zoo/zookeeper-license.png
* position: 5 0
* actions:
    * map: [Prueba el mapa de habilidades para principiantes](/skillmap/beginner)
    * editor: [Edita tu proyecto](/)
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/zookeeper-license.pdf
        * preview: /static/skillmap/zoo/zookeeper-license.png
    * completion-badge:
        * image: /static/badges/badge-zoo.png
        * name: Día de cuidador de zoo
