# sprite-fx

Funciones auxiliares para editar sprites en MakeCode Arcade.

Funciones auxiliares para editar sprites en MakeCode Arcade.

## Funciones

Esta extensión ofrece funciones auxiliares para sprites en cinco grupos:

### Rotación
- Girar un ángulo relativo
- Fijar/consultar/restablecer la rotación absoluta
- Orientar en una dirección concreta
- Orientar hacia otro sprite
- Giro suave durante un tiempo

### Transformación
- Voltear horizontalmente
- Voltear verticalmente

### Efectos
- Fijar la opacidad/transparencia de un sprite (simulada con tramado)
- Cambiar un índice de la paleta por otro
- Añadir un contorno de 1 px alrededor de los píxeles no transparentes

### Movimiento
- Consultar la distancia entre dos sprites
- Consultar el ángulo de un sprite a otro
- Mover el sprite hacia delante en la dirección del ángulo de rotación actual
- Hacer que un sprite orbite alrededor de un punto durante un tiempo

### Imagen
- Copiar la imagen actual de un sprite en otro sprite
- Estampar la imagen del sprite en el fondo en la posición actual
- Recortar los bordes transparentes de la imagen del sprite

## Uso

## Ejemplos de API

```typescript
let miSprite = sprites.create(img`...`, SpriteKind.Player)
let other = sprites.create(img`...`, SpriteKind.Enemy)

// Rotation
spriteFx.rotate(miSprite, 45)
spriteFx.setRotation(miSprite, 90)
let rot = spriteFx.rotation(miSprite)
spriteFx.resetRotation(miSprite)
spriteFx.faceDirection(miSprite, 270)
spriteFx.faceToward(miSprite, other)
spriteFx.smoothRotate(miSprite, 180, 1000)

// Transform
spriteFx.flipHorizontal(miSprite)
spriteFx.flipVertical(miSprite)

// Effects
spriteFx.setOpacity(miSprite, 60)
spriteFx.recolor(miSprite, 2, 9)
spriteFx.outline(miSprite, 1)

// Movement
let d = spriteFx.distanceBetween(miSprite, other)
let a = spriteFx.angleBetween(miSprite, other)
spriteFx.moveForward(miSprite, 12)
spriteFx.orbitAroundPoint(miSprite, 80, 60, 30, 90, 2000)

// Image
spriteFx.cloneSpriteImage(miSprite, other)
spriteFx.stampToBackground(miSprite)
spriteFx.cropTransparentBorder(miSprite)
```

## Categoría de bloques

- Nombre de la categoría: **Sprite FX**
- Color de la categoría: `#00A19B`

## Notas

- Los ángulos se dan en grados (no en radianes)
- Los ángulos positivos giran en el sentido de las agujas del reloj
- La opacidad se simula con tramado (las imágenes de Arcade no admiten un canal alfa real por píxel)
- Las rotaciones y los efectos guardan una imagen original interna para poder encadenarse de forma fiable

## Ayuda

Si tienes problemas o quieres pedir funciones, abre una incidencia (issue) en el repositorio.

Fuente: [kohanmathers/makecodespritefx](https://github.com/kohanmathers/makecodespritefx/tree/v1.3.0) (v1.3.0)

```package
sprite-fx
```
