# Juego de saltos en la jungla
* name: Juego de saltos en la jungla
* description: ¡Crea un alocado juego de desplazamiento lateral llamado Jungle Jump! En estas actividades programarás a tu mono, añadirás plataformas mágicas, lanzarás explosivos y recogerás tesoros en dos niveles personalizables.
* infoUrl: skillmap/educator-info/jungle-map-info
* bannerUrl: /static/skillmap/jungle/jungle6.gif
* backgroundurl: /static/skillmap/backgrounds/jungle-bg.png
* primarycolor: #2EA9B0
* secondarycolor: #F392BD
* tertiarycolor: #83C252
* highlightcolor: #FAED28
* alternatesources: github:https://github.com/microsoft/pxt-skillmap-sample/skillmap.md



## Build a Platformer Game!
* name: Juego de saltos en la jungla
* layout: manual

### jungle1
* allowcodecarryover: false
* name: Mono en movimiento
* type: tutorial
* description: ¡Haz que tu jugador salte y corra!
* url: /skillmap/jungle/jungle1
* imageUrl: /static/skillmap/jungle/jungle1.gif
* tags: easy
* next: jungle2
* position: 0 2

### jungle2
* name: Game Over
* type: tutorial
* description: ¡Añade plantas venenosas y valiosas esferas a tu juego!
* url: /skillmap/jungle/jungle2
* imageUrl: /static/skillmap/jungle/jungle2.gif
* tags: easy, tiles, tilemaps
* next: jungle3
* position: 1 2

### jungle3
* name: Grandes saltos
* type: tutorial
* description: ¡Añade el código para crear plataformas pulsando un botón!
* url: /skillmap/jungle/jungle3
* imageUrl: /static/skillmap/jungle/jungle3.gif
* tags: easy, events
* next: jungle4
* position: 1 3

### jungle4
* name: ¡Por los aires!
* type: tutorial
* description: ¡Despeja plataformas con dinamita!
* url: /skillmap/jungle/jungle4
* imageUrl: /static/skillmap/jungle/jungle4.gif
* tags: easy, events, overlap
* next: jungle5
* position: 2 3

### jungle5
* name: ¡Cuidado!
* type: tutorial
* description: Haz que tu dinamita sea un poquito peligrosa.
* url: /skillmap/jungle/jungle5
* imageUrl: /static/skillmap/jungle/jungle5.gif
* tags: easy, events, overlap, lives
* next: jungle6
* position: 2 2


### jungle6
* name: Animaciones
* type: tutorial
* description: ¡Anima a tu mono!
* url: /skillmap/jungle/jungle6
* imageUrl: /static/skillmap/jungle/jungle6.gif
* tags: easy, animations
* next: jungle7
* position: 2 1


### jungle7
* name: Nivel extra
* type: tutorial
* description: ¡Añade otro nivel al final de tu juego para divertirte aún más!
* url: /skillmap/jungle/jungle7
* imageUrl: /static/skillmap/jungle/jungle7.gif
* tags: easy, levels, tilemaps
* next: jungle8, platformer-cert-1
* position: 3 1


### jungle8
* name: Hazlo tuyo
* type: tutorial
* description: ¡Cambia tus imágenes y mapas de teselas y conviértelo en tu propio juego!
* url: /skillmap/jungle/jungle8
* imageUrl: /static/skillmap/jungle/jungle8.gif
* tags: intermediate, art, assets
* position: 4 0


### platformer-cert-1
* name: ¡Enhorabuena!
* kind: completion
* type: certificate
* imageUrl: /static/skillmap/certificates/jungle-cert.png
* url: /static/skillmap/certificates/jungle-cert.pdf
* position: 4 1
* actions:
    * map: [Prueba Space Explorer](/skillmap/space)
    * editor: [Edita tu proyecto](/)
* rewards:
        * certificate:
            * url: /static/skillmap/certificates/jungle-cert.pdf
            * preview: /static/skillmap/certificates/jungle-cert.png
        * completion-badge:
            * image: /static/badges/badge-jungle.png
            * name: Juego de saltos en la jungla