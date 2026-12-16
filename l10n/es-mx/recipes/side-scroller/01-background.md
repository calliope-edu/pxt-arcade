# Carrera con desplazamiento lateral

## {Introducción @unplugged}

Crea un juego de carreras de carros con desplazamiento lateral en el que saltas obstáculos para llegar a la línea de meta.

![Carrera de carros en el juego](/static/recipes/side-scroller/car-race.gif)

## {Paso 1 - Fijar el color de fondo}

Primero, fija el color de fondo de tu juego de carreras. Desde el cajón ``||scene:Escenario||`` de la caja de herramientas, arrastra un bloque ``||scene:establecer color de fondo a||`` al área de trabajo. Colócalo dentro del bloque ``||loops:al inicio||``.

En el bloque ``||scene:establecer color de fondo a||``, haz clic en el óvalo gris para elegir un color.

![Color de fondo](/static/recipes/side-scroller/background-color.png)

```blocks
scene.setBackgroundColor(6)
```

## {Paso 2 - Crear un mapa de teselas}

Ahora vamos a usar un mapa de teselas para la carretera de nuestro juego. Desde el cajón ``||scene:Escenario||`` de la caja de herramientas, arrastra un bloque ``||scene:establecer mapa de baldosas a||`` dentro del bloque ``||loops:al inicio||``, debajo del bloque ``||scene:establecer color de fondo a||``.

![Fijar mapa de teselas](/static/recipes/side-scroller/set-tilemap.png)

```blocks
scene.setBackgroundColor(6)
tiles.setTilemap(tilemap`level_0`)
```

## {Paso 3 - Fijar el tamaño del lienzo}

En el bloque ``||scene:establecer mapa de baldosas a||``, haz clic en el cuadrado gris para abrir el editor de mapas de teselas.

Abajo a la izquierda, ajusta el tamaño del lienzo a **50** por **8** píxeles. Así el fondo de tu juego será muy ancho y bajo.

![Tamaño del lienzo](/static/recipes/side-scroller/canvas-size.png)

## {Paso 4 - Dibujar la carretera}

Elige una **tesela** de la galería de teselas o dibuja tu propia tesela para la pista de carreras. En la sección **Varios** de la galería de teselas encontrarás una tesela de carretera que puedes usar.

Haz clic en el icono del **lápiz** y dibuja la carretera a lo largo del borde inferior del lienzo de tu mapa de teselas.

![Tesela de carretera](/static/recipes/side-scroller/road-tile.png)

## {Paso 5 - Crear obstáculos}

Vuelve a abrir el editor de mapas de teselas haciendo clic en el cuadrado del bloque ``||scene:establecer mapa de baldosas a||``. Esta vez vamos a crear un obstáculo que tu carro tendrá que saltar.

Elige una tesela de la galería o dibuja tu propia tesela para un obstáculo: ¡puede ser agua, lava ardiente o pinchos!

Coloca hasta tres teselas de obstáculo seguidas en distintos lugares en medio de tu carretera.

![Obstáculos](/static/recipes/side-scroller/obstacles.png)

## {Paso 6 - Crear la línea de meta}

Abre de nuevo el editor de mapas de teselas haciendo clic en el cuadrado del bloque ``||scene:establecer mapa de baldosas a||``. Ahora vamos a crear la línea de meta de nuestra carrera.

Elige una tesela de la galería o dibuja tu propia tesela para la línea de meta y dibújala en el borde derecho del lienzo de tu mapa de teselas.

![Línea de meta](/static/recipes/side-scroller/finish-line.png)

## {Paso 7 - Dibujar los muros}

Entra por última vez en el editor de mapas de teselas. Por último, vamos a añadir muros sobre la carretera de nuestro mapa de teselas para que nuestro carro pueda circular por ellos.

Haz clic en la herramienta **Muro** y dibuja con ella a lo largo de las teselas de carretera.

![Muros](/static/recipes/side-scroller/walls.png)

## {Paso 8 - Pista de carreras terminada}

En el simulador ves ahora una parte de tu nueva pista de carreras. Todavía no se ve toda la pista, pero el resto aparecerá en cuanto tu carro avance.

```blocks
scene.setBackgroundColor(6)
tiles.setTilemap(tilemap`level`)
```

## {¡Lo has conseguido! @unplugged}

Ahora vamos a construir un carro de carreras y darle propiedades de movimiento para que recorra la pista que acabas de crear.

|      |
|:----:|
| [![Crear el carro](/static/recipes/side-scroller/02-create-car.gif)](#recipe:/recipes/side-scroller/02-create-car) |
| [**Crear un carro de carreras**](#recipe:/recipes/side-scroller/02-create-car) |


```jres
{
    "transparency16": {
        "data": "hwQQABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true
    },
    "tile1": {
        "data": "hwQQABAAAAAAAAAA/8z//wAAAMzP/P//wP////////8AAAD//8zM/AAAAADw////AAAAAP////8AAMz8/////8D////PzP//AAD///////8AAADw///P/wAAAADM////AAAAAPD///8AAPD//8zM/8D//8z8////AMD8//z//P8AAAAAAP/PzA==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true
    },
    "level": {
        "id": "level",
        "mimeType": "application/mkcd-tilemap",
        "data": "MTAzMjAwMDgwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDMwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAzMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMzAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDMwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAzMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMzAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDMwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDIwMjAyMDEwMTAxMDEwMTAxMDEwMTAyMDIwMjAxMDEwMTAxMDEwMTAxMDIwMjAyMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAyMjIyMjIyMjIyMDIwMDIyMjIyMjIyMDAyMDIyMjIyMjAwMjAyMjIyMjIyMjIyMjIyMg==",
        "tileset": [
            "myTiles.transparency16",
            "sprites.vehicle.roadHorizontal",
            "myTiles.tile1",
            "sprites.dungeon.greenOuterEast0"
        ]
    },
    "level_0": {
        "id": "level_0",
        "mimeType": "application/mkcd-tilemap",
        "data": "MTAxMDAwMTAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMA==",
        "tileset": [
            "myTiles.transparency16"
        ]
    },
    "*": {
        "mimeType": "image/x-mkcd-f4",
        "dataEncoding": "base64",
        "namespace": "myTiles"
    }
}
```