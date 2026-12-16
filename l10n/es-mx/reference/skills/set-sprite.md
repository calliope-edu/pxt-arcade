## Añadir un sprite principal

Añade un sprite principal a tu proyecto.

Tu sprite principal suele ser tu personaje, pero también puede ser un texto u otro elemento importante.

Si tu sprite principal es un personaje, seguramente querrás moverlo con el control. Además, probablemente querrás mantenerlo en la pantalla o hacer que la cámara lo siga cuando salga de la zona de juego.


### Código de ejemplo

Mantener el sprite principal en la pantalla:

```block
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
controller.moveSprite(miSprite)
miSprite.setFlag(SpriteFlag.StayInScreen, true)

```


Seguir al sprite principal con la cámara:

```block
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
controller.moveSprite(miSprite)
scene.cameraFollowSprite(miSprite)

```

### Preparar tu nuevo sprite

En general, el código para preparar tu sprite va dentro del contenedor **al iniciar**. Si ya tienes más experiencia, puedes preparar tu sprite en una función y llamar a esa función en **al iniciar**.

#### Darle un nombre al sprite

El primer argumento del bloque **fijar [miSprite] a** es el nombre de la [__*variable*__](#varied "un nombre que guarda el sitio para algo que puede cambiar") que representa al sprite en tu programa. Por ejemplo, si llamas a tu sprite **miSprite**, tienes que fijarte en elegir también **miSprite** en otros bloques que fijan sus propiedades.


#### Fijar el tipo de sprite

El último argumento del bloque **fijar [miSprite] a** es el [__*tipo*__](#kindness "el grupo (o clase) al que pertenece"). Con él fijas a qué grupo pertenece el sprite. Si fijas un sprite como tu personaje principal, normalmente deberías dejar el **tipo** en **Player**.


#### Editar la imagen del sprite

Haz clic en el cuadrado gris (dentro del óvalo gris) para ir al editor de imágenes. Allí puedes hacer una de estas tres cosas:

1. Dibujar una imagen en el **editor de imágenes**
![Editor de imágenes](/static/reference/image-editor-01.jpg "Este es el editor de imágenes" )

2. Cambiar a la **Galería** y elegir una imagen de la biblioteca principal
![Galería](/static/reference/image-editor-02.jpg "Esta es la galería" )

3. Cambiar a **Assets** (recursos) y elegir una imagen de la biblioteca del proyecto
![Editor de recursos](/static/reference/image-editor-03.jpg "Este es el editor de recursos" )


#### Dibujar con el editor de imágenes

El editor de imágenes de Arcade es un programa de dibujo de píxeles en el que puedes dibujar con tu paleta de 16 colores.

Aquí tienes un resumen de las herramientas que puedes usar:
![Editor de imágenes con etiquetas](/static/reference/image-editor-04.jpg "Editor de imágenes con etiquetas")
