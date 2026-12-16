# Sin Bluetooth (solo USB)

Normalmente, cada juego para el Calliope mini incluye también todo lo necesario para transferir el siguiente programa por **Bluetooth** con la app de Calliope mini (pulsa Reset 3 veces: la matriz de LED muestra el patrón de emparejamiento). Esto ocupa unos 140 KB de memoria del Calliope mini.

![Cable USB en vez de Bluetooth](/static/libs/usb-only.png)

Con esta extensión, el juego se crea **sin transferencia por Bluetooth**. El juego obtiene unos **140 KB más de espacio**, pero a partir de entonces solo se puede transferir con el **cable USB** (descarga en la unidad MINI o con «Conectar Calliope mini»).

## ~ hint

**Se añade automáticamente:** Si un juego es demasiado grande para Bluetooth, el editor añade esta extensión por sí solo y muestra un aviso. La descarga funciona entonces como siempre por USB.

## ~

## Volver a Bluetooth

Mientras haya un juego así en el Calliope mini, pulsar Reset 3 veces ya no inicia el modo de emparejamiento. Así vuelves a transferir por Bluetooth:

1. Haz el juego más pequeño, si era demasiado grande.
2. Quita esta extensión: cambia a **JavaScript**, abre el **Explorador** debajo del simulador y haz clic en la papelera junto a **usb-only**.
3. Transfiere el juego **una vez por USB**. Después, Bluetooth vuelve a funcionar (pulsa Reset 3 veces).

```package
usb-only
```
