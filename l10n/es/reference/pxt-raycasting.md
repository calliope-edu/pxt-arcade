# pxt-raycasting

(Debate en el foro de MakeCode Arcade: 
[Raycasting 3D render with directional animation sprites](https://forum.makecode.com/t/raycasting-3d-render-blocks-edition/12921/) )

## Descripción breve:
Una extensión para MakeCode Arcade que muestra un mapa de teselas (tilemap) en una vista 2,5D (una perspectiva 3D que necesita menos cálculo) con animaciones de sprites según la dirección, 
basada en el [mapa 3D](https://forum.makecode.com/t/3d-raycasting-in-arcade/474) de mmoskal

## Inicio rápido
* En el fondo, este renderizador simplemente dibuja un juego clásico de mapa de teselas en una «vista 3D»
* Llama a setTilemap() y muévete con las flechas
* Programa tu juego como siempre
    * Sprites: se recomienda sprite.setScale(0.5) para cada uno; las animaciones según la dirección se fijan con el bloque de animación incluido.
    * Funciona con la mayoría de los bloques y extensiones de Arcade: sprite, proyectil, superposición, ...
    * excepto los que dibujan directamente en la pantalla, efectos de sprite ...
* Controla la posición de la vista y el tamaño de colisión con el sprite «myself» incluido, y la dirección de la vista con el bloque «setViewAngle»
* Cambia el modo de vista con el bloque «setViewMode to tilemap(2D)/raycasting(3D)»
* Acerca o aleja la vista fijando fov

## Funciones:
* Cambio entre la vista de mapa de teselas (2D original) y la vista raycasting (3D por defecto) con el bloque «set mode» incluido
    * En el modo de mapa de teselas casi todo se dibuja con las funciones originales de Arcade, así que todo debería funcionar como siempre
* Funciona con la mayoría de los bloques de Arcade:
    * Mapa de teselas: editor de mapas de teselas, todos los bloques: colocar un sprite en una tesela concreta/aleatoria, ...
    * Sprite: edita los sprites igual que en otros proyectos de mapa de teselas, con casi todos los bloques:
        * fijar imagen, posición, velocidad, aceleración, escala, tipo, seguir, destruir, ... 
        * Nota: un sprite del tamaño de una tesela y una pared no guardan una buena proporción en la vista 3D, por eso se recomienda reducirlo con setScale() a 0,5 o menos, o usar imágenes pequeñas para los sprites.
        * excepto z (distinto que en el mundo 3D)
        * excepto funciones que dibujan directamente en la pantalla (efectos, decir)
    * Proyectil: todo, excepto crear desde el lado (el lado es distinto en 3D que en 2D)
    * Motor de física de Arcade: pared, rebote, eventos de superposición, ... (mira los problemas conocidos)
* Sprite «myself» predefinido para eventos físicos en tu código, tipo=Player; por defecto la cámara lo sigue. Úsalo como un sprite normal, solo que no lo puedes ver en la vista 3D.
* Ofrece un bloque para fijar animaciones de un sprite según la dirección con el editor de animaciones de Arcade. Ahora mismo, como máximo 4 direcciones, pero podrían ser tantas como quieras: avisa si necesitas más.
* Ofrece un bloque de evento que ejecuta código cuando cambia la dirección entre «myself» y un sprite; funciona con los bloques de animación incorporados y con la extensión «Character Animation» de Richard.
* FOV (campo de visión): acerca o aleja la vista cambiando la propiedad «fov»
* Minimapa eliminado, porque ya hay un mapa de teselas a tamaño original y en tiempo real. Avisa si lo necesitas.
* offsetZ para sprites crea un efecto de flotar, pero solo afecta al dibujo en la vista 3D; así que puede haber colisiones aunque los sprites estén muy lejos en el eje Z en la vista 3D
* Ofrece saltar/moverse con parámetros de altura y duración para sprites; la velocidad y la aceleración se calculan automáticamente.
* Admite el Sprite.sayText() original, escalado junto con los sprites
* Otras incompatibilidades: splash/showLongText funcionan, pero la parte transparente queda vacía, aunque allí debería dibujarse la vista 3D.

## Problemas conocidos:
* Rendimiento: para ser compatible con los bloques existentes se añadió mucho código; el rendimiento baja bastante y habrá que optimizarlo más adelante.
* El motor de física de Arcade funciona bien si la imagen del sprite es cuadrada. Si no lo es, por ejemplo con un árbol alto, la colisión en el eje y ocurre antes de llegar a la pared. 
    * Motivo: el motor de física trabaja en modo 2D y toma la imagen del sprite como su tamaño (en x y en y). En cambio, el renderizador 3D usa el ancho de la imagen como tamaño para los ejes x e y, y la altura como tamaño del sprite en el eje Z. Si hace falta, esto se podría arreglar en el futuro sobrescribiendo el motor de física.

Fuente: [aqeeaqee/pxt-raycasting](https://github.com/aqeeaqee/pxt-raycasting/tree/v0.3.18) (v0.3.18)

```package
pxt-raycasting
```
