# Minimapas

### Uso básico
Así se usa el minimapa de forma sencilla:
![arcade-screenshot (3)](/static/libs/arcade-minimap/image1.png)
![](/static/libs/arcade-minimap/image2.png)

### Incluir objetos
Para mostrar objetos en el minimapa, usa el bloque "dibujar (miSprite) en (myMinimap)":
![arcade-screenshot (4)](/static/libs/arcade-minimap/image3.png)
![](/static/libs/arcade-minimap/image4.png)

### Actualizar el minimapa
Para actualizar el minimapa continuamente según los movimientos de los objetos y los cambios en el mapa de teselas, usa "al actualizar el juego":
![arcade-screenshot (5)](/static/libs/arcade-minimap/image5.png)
![download](/static/libs/arcade-minimap/image6.gif)

### Proyectos de ejemplo
Echa un vistazo en el foro: https://forum.makecode.com/t/minimap-extension-beta/1709

### Notas sobre el rendimiento
Si actualizas el minimapa con un bloque "al actualizar el juego" o "para siempre", tu juego puede ir mucho más lento si:
 - se dibujan muchos objetos en el minimapa
 - el mapa de teselas es muy grande
 - las actualizaciones se hacen más a menudo que cada 500 ms

Si tu juego va lento, actualiza el minimapa con menos frecuencia.

Fuente: [microsoft/arcade-minimap](https://github.com/microsoft/arcade-minimap/tree/v0.6.1) (v0.6.1)

```package
arcade-minimap
```
