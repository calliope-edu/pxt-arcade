# Extensiones sencillas
### @explicitHints true

## {Introducción @showdialog}

Con las extensiones, los usuarios de Arcade pueden crear partes de su código y compartirlas con otras personas muy fácilmente. 
En este tutorial usarás la extensión ``||corgio:corgio||`` para construir un sencillo juego de plataformas. 

La extensión ya está cargada en este tutorial, pero también puedes cargarla 
en otros proyectos, como se muestra abajo.

![Añadir la extensión Corgio](/static/tutorials/simple-extensions/add-corgio.gif)



## {Paso 2}

Primero vamos a crear nuestro Corgio. 

---



- :paw: Abre ``||corgio:Corgi||`` y busca <br/> 
``||variables(corgio):set myCorg to||``<br/>
y arrástralo al contenedor ``||loops(noclick):al inicio||`` que ya está en el área de trabajo. 

---

El corgi debería aparecer en el lado izquierdo de la pantalla.


#### ~ tutorialhint

```blocks
//@highlight
let myCorg: Corgio = corgio.create(SpriteKind.Player)
```

## {Paso 3}

Ahora vamos a hacer que nuestro personaje se mueva a la izquierda y a la derecha con las flechas del control. 

---

- :paw: Añade <br/> 
``||corgio:make myCorg move left and right with arrow keys||``  <br/> 
y <br/>
``||corgio:make myCorg jump if up arrow key is pressed||`` <br/> 
debajo de ``||variables(noclick):set myCorg to||``.

#### ~ tutorialhint

```blocks
let myCorg: Corgio = corgio.create(SpriteKind.Player)
//@highlight
myCorg.horizontalMovement()
//@highlight
myCorg.verticalMovement()
```

## {Paso 4}

El Corgio es un poco aburrido si su imagen no cambia nunca.

---

- :paw: Para cambiarlo, toma <br/>
``||corgio:change image when myCorg is moving||``<br/>
y ponlo en cualquier sitio debajo de <br/>
``||variables(noclick):set myCorg to||``.


#### ~ tutorialhint

```blocks
let myCorg: Corgio = corgio.create(SpriteKind.Player)
myCorg.horizontalMovement()
myCorg.verticalMovement()

//@highlight
myCorg.updateSprite()
```

## {Paso 5}

Vamos a añadir un escenario al juego con un mapa de teselas.

~hint ¿Qué es un mapa de teselas? 🤷🏽‍♀️

---

Un mapa de teselas es un mapa del juego formado por teselas individuales. Puedes poner imágenes en las casillas 
y convertir algunas de esas casillas en paredes sólidas. Para este tutorial ya se ha añadido un mapa de teselas, ¡pero
también puedes crear el tuyo!

- Pon el tamaño del mapa de teselas en ``20x8``
- Dibuja algunas plataformas en las que pueda ponerse el corgi
- Haz clic en el icono de pared para cubrir tus plataformas con paredes rojas

(No te preocupes, la marca roja no se ve al jugar).

![Animación que muestra cómo queda este paso terminado](/static/tutorials/simple-extensions/create-tilemap.gif)


hint~

---

- :tree: Añade de la categoría ``||scene:Escenario||`` <br/>
el bloque <br/>
``||scene:establecer mapa de baldosas a||`` <br/>
dentro del contenedor ``||loops(noclick):al inicio||``.

#### ~ tutorialhint

```blocks
let myCorg = corgio.create(SpriteKind.Player)
myCorg.horizontalMovement()
myCorg.verticalMovement()
myCorg.updateSprite()

//@highlight
tiles.setTilemap(tilemap`level_0`)
```

## {Paso 6}

La cámara debe seguir al Corgio cuando salga de la pantalla.

---

- :paw: Toma <br/>
``||corgio:make camera follow myCorg left and right||`` <br/>
y ponlo en cualquier sitio debajo de <br/>
``||variables(noclick):set myCorg to||``.



#### ~ tutorialhint

```blocks
let myCorg = corgio.create(SpriteKind.Player)
myCorg.horizontalMovement()
myCorg.verticalMovement()
myCorg.updateSprite()
tiles.setTilemap(tilemap`level_0`)
//@highlight
myCorg.cameraFollow()
```

## {Paso 7}

Al final del mapa de teselas necesitamos una columna de una tesela distinta a todas las demás teselas del mapa.
Será la meta del jugador.

---

- :mouse pointer: Haz clic en el icono del mapa de teselas del bloque <br/>
``||scene(noclick):establecer mapa de baldosas a||`` <br/>
en el área de trabajo. 

- :paint brush: Añade una columna completa de teselas que no aparezcan en ningún otro sitio del 
juego... ¡pero **no** añadas marca de pared! El corgi tiene que poder atravesar estas teselas.  


![Animación que muestra cómo queda este paso terminado](/static/tutorials/simple-extensions/corgi-column.gif)



#### ~ tutorialhint

![Animación que muestra cómo queda este paso terminado](/static/tutorials/simple-extensions/corgi-column.gif)



## {Paso 8}

Vamos a activar una **VICTORIA** cuando el corgi llegue a la nueva columna.

---

- :tree: Abre ``||scene:Escenario||`` y añade <br/>
``||scene:cuando el sprite de tipo Jugador coincide con [ ] en||``<br/>
al área de trabajo. 

- :mouse pointer: Haz clic en la tesela de cuadros y elige la tesela que usaste como meta.

- :circle: Dentro del contenedor de superposición, añade un bloque<br/>
``||game:fin del juego <LOSE>||``<br/>
.

- :mouse pointer:  Haz clic en ``LOSE`` para cambiarlo a ``WIN``.


#### ~ tutorialhint

```blocks
//@highlight
scene.onOverlapTile(SpriteKind.Player, sprites.builtin.coral0, function (sprite, location) {
    game.gameOver(true)
})
let myCorg = corgio.create(SpriteKind.Player)
myCorg.horizontalMovement()
myCorg.verticalMovement()
myCorg.updateSprite()
myCorg.cameraFollow()
tiles.setTilemap(tilemap`level_1`)
```

## {¡Lo lograste!}

**¡¡Enhorabuena!! ¡Tu sencillo juego de plataformas está listo! **

Intenta llegar a la columna del final del nivel.



```blockconfig.global

tiles.setTilemap(tilemap`level_0`)

```


```jres
{
    "transparency16": {
        "data": "hwQQABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==",
        "mimeType": "image/x-mkcd-f4",
        "tilemapTile": true
    },
    "level_0": {
        "id": "level_0",
        "mimeType": "application/mkcd-tilemap",
        "data": "MTAxNDAwMDgwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAxMDEwMTAxMDEwMTAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAxMDEwMTAxMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAyMDIyMjIwMjAwMDAwMDAwMDAwMDAwMDAwMDAwMjIyMjAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAyMjIyMjIyMjIyMDIwMDAwMDAwMA==",
        "tileset": [
            "myTiles.transparency16",
            "sprites.builtin.oceanDepths4",
            "sprites.builtin.oceanDepths0"
        ]
    },
    "level_1": {
        "id": "level_1",
        "mimeType": "application/mkcd-tilemap",
        "data": "MTAxNDAwMDgwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDMwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAzMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMzAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMjAyMDIwMjAwMDMwMDAxMDEwMTAxMDEwMTAwMDAwMDAwMDAwMDAwMDAwMjAwMDAwMDAzMDAwMDAwMDAwMDAwMDAwMDAxMDEwMTAxMDIwMjAyMDIwMDAwMDAwMzAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAyMDAwMDAwMDAwMDAwMDMwMTAxMDEwMTAxMDEwMTAxMDEwMTAxMDIwMDAwMDAwMDAwMDAwMDAzMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAyMjIyMDAyMDIyMjIwMjAwMDAwMDIwMDAwMDAwMDAwMDAwMjIyMjIyMjIwMDAwMDAwMDAwMDAwMDAwMDIwMDAwMDAyMjIyMjIyMjIyMjIwMDAwMDAwMA==",
        "tileset": [
            "myTiles.transparency16",
            "sprites.builtin.oceanDepths4",
            "sprites.builtin.oceanDepths0",
            "sprites.builtin.coral0"
        ]
    },
    "*": {
        "mimeType": "image/x-mkcd-f4",
        "dataEncoding": "base64",
        "namespace": "myTiles"
    }
}
```

```package
corgio
```
