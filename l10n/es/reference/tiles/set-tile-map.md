# fijar mapa de teselas

Coloca teselas de imagen formando un patrón en el escenario.

```sig
scene.setTilemap(null)
```

Tu escenario de juego contiene un [mapa de teselas](/reference/scene/tile-map). Un mapa de teselas es una disposición (un patrón) de teselas de imagen que llenan una parte del escenario. Al principio, el escenario tiene un mapa de teselas vacío y no se muestra ningún patrón de teselas. Para construir tu escenario, creas algunas teselas en el editor de mapas de teselas y las colocas en el escenario.

El mapa de teselas usa una imagen como plano para asignar las teselas al escenario. Los números de la imagen son identificadores (un índice) de las teselas de imagen añadidas al escenario. Los índices de teselas se colocan en distintos lugares del mapa para crear lo que se muestra en el escenario.

## Parámetros

* **tilemap**: una [imagen](/types/image) cuyos píxeles contienen los índices de las imágenes de tesela que se muestran en el escenario.

## Ejemplo #example

// TODO ejemplo

## Véase también #seealso

[mapa de teselas](/reference/scene/tile-map)
