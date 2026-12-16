# Salva el bosque
* name: Salva el bosque
* description: Los últimos veranos han sido de los más calurosos desde que hay registros y el servicio forestal te necesita para mantener los incendios bajo control. ¡Programa con bloques tu avión apagafuegos y prepara la tecnología para que tu equipo de tierra te ayude a salvar el bosque! Haz doble clic en el primer nivel para empezar.
* infoUrl: skillmap/educator-info/forest-map-info
* bannerUrl: /static/skillmap/forest/forest6.gif
* backgroundurl: /static/skillmap/backgrounds/forest-comp.png
* primarycolor: #b27ea3
* secondarycolor: #ffffff
* tertiarycolor: #249fa5
* highlightcolor: #fcd34b
* completednodecolor: #466849


## Save the Forest
* name: Salva el bosque
* layout: manual

### forest1
* allowcodecarryover: false
* name: Prepara tu avión
* type: tutorial
* description: ¡Prepara tu avión apagafuegos para llegar a cualquier sitio donde te necesiten!
* url: /skillmap/forest_new/forest1
* imageUrl: /static/skillmap/forest/forest1.gif
* tags: easy, sprite, movement
* next: forest2
* position: 0 0

### forest2
* name: 🔥 Al rojo vivo 🔥
* type: tutorial
* description: ¡Añade fuegos aleatorios a tu mapa con bucles!
* url: /skillmap/forest_new/forest2
* imageUrl: /static/skillmap/forest/forest2.gif
* tags: easy, loops, sprites
* next: forest3
* position: 1 0

### forest3
* name: Combate el fuego
* type: tutorial
* description: Equipa tu avión con una manguera de agua para mantener los fuegos bajo control.
* url: /skillmap/forest_new/forest3
* imageUrl: /static/skillmap/forest/forest3.gif
* tags: easy, events, sprites
* next: forest4
* position: 1 1

### forest4
* name: Se extiende como la pólvora
* type: tutorial
* description: Muchas cosas influyen en lo rápido que se extiende un fuego. En esta actividad añadirás variables para cambiar el riesgo de incendio.
* url: /skillmap/forest_new/forest4
* imageUrl: /static/skillmap/forest/forest4.gif
* tags: easy, variables, overlaps
* next: forest5
* position: 2 1

### forest5
* name: Todo bajo control
* type: tutorial
* description: ¡La informática es más importante que nunca para combatir incendios! ¡Añade tecnología para que tus pilotos estén siempre al día!
* url: /skillmap/forest_new/forest5
* imageUrl: /static/skillmap/forest/forest5.gif
* tags: easy, custom
* next: forest-cert
* position: 2 2



### forest-cert
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* url: /static/skillmap/certificates/forest-cert.pdf
* imageUrl: /static/skillmap/certificates/forest-cert.png
* next: forest6
* position: 3 2
* rewards:
    * certificate:
        * url: /static/skillmap/certificates/forest-cert.pdf
        * preview: /static/skillmap/certificates/forest-cert.png
    * completion-badge:
        * image: /static/badges/badge-forest.png
        * name: Salva el bosque
* actions:
    * map: [Prueba Salto en la jungla](/skillmap/jungle)
    * map: [Prueba Explorador espacial](/skillmap/space)
    * editor: [Edita tu proyecto con todas las herramientas] (/)


### forest6
* name: ¡Sigue adelante!
* type: tutorial
* description: Añade sonidos y animaciones para darle estilo a tu juego.
* url: /skillmap/forest_new/forest6
* imageUrl: /static/skillmap/forest/forest6.gif
* tags: custom, animation, sounds
* position: 4 2