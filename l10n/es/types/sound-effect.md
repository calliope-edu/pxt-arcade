# Efecto de sonido

Un **efecto de sonido** es un objeto de datos que se crea a partir de una expresión de sonido. Una expresión de sonido es un grupo de parámetros que definen un sonido, por ejemplo la forma de onda, el volumen, la frecuencia y la duración.

Un sonido se genera a partir de una expresión basada en una forma de onda básica. Para generar una onda de sonido, los datos del sonido tienen que pasar durante un tiempo de una cresta alta a un valle bajo y repetirse. Las crestas y los valles son las amplitudes positivas y negativas de la onda por encima y por debajo de la línea cero. El volumen controla la amplitud de la onda.

Cuando el sonido se reproduce por un altavoz o unos auriculares, las vibraciones producen ondas de presión que nuestros oídos perciben como sonido.

### ~ hint

#### Sonidos y expresiones de sonido

En el código, un **efecto de sonido** es un objeto de datos complejo que contiene datos de todos los elementos que representan un sonido. Entre ellos está la información sobre las frecuencias y los volúmenes en distintos momentos durante la duración del sonido. Una **SoundExpression** es otro tipo de datos que ayuda a crear un **efecto de sonido**. Contiene los datos de cómo se genera el sonido. Muchos de ellos los fijas cuando editas un sonido.

El código para crear y reproducir un sonido a partir de una expresión de sonido podría ser así:

```typescript-ignore
let mySound = music.createSoundEffect(WaveShape.Sine, 2000, 0, 1023, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear)
music.playSoundEffect(mySound, SoundExpressionPlayMode.UntilDone)
```

### ~

## Editar sonidos

Si haces clic en la forma de onda del bloque ``||music:reproducir sonido||``, aparece el editor de sonidos. El editor de sonidos fija el parámetro de expresión de sonido, con opciones para **forma de onda**, **duración**, rango de **frecuencia**, rango de **volumen**, **efecto** e **interpolación**.

![Editor de sonidos](/static/types/sound/sound-editor.png)

Tanto la frecuencia como el volumen pueden empezar y terminar con valores distintos a lo largo de la duración del sonido.

## Forma de onda

La forma de onda se elige para crear un sonido natural o sintético. Algunas formas de onda también pueden generar señales si se envían por un pin en vez de por un altavoz o unos auriculares.

### Onda sinusoidal

La forma de onda que corresponde al sonido natural es la onda sinusoidal. Este tipo de onda aparece en la música y en la voz.

![Onda sinusoidal](/static/types/sound/sine-wave.png)

### Onda de diente de sierra

Una onda de diente de sierra tiene un flanco que sube en vertical y un flanco que baja en línea recta. Su forma se parece a los dientes de una sierra.

![Onda de diente de sierra](/static/types/sound/sawtooth-wave.png)

### Onda triangular

La onda triangular tiene un flanco de subida y uno de bajada simétricos. Forma triángulos en la forma de onda.

![Onda triangular](/static/types/sound/triangle-wave.png)

### Onda cuadrada

Una onda cuadrada tiene flancos de subida y de bajada verticales, con un tramo plano arriba y abajo. Los tramos planos corresponden al volumen fijado para el sonido. Las ondas cuadradas se usan a veces para representar datos digitales y producen un sonido "electrónico".

![Onda cuadrada](/static/types/sound/square-wave.png)

### Ruido

La onda de ruido se genera a partir de frecuencias y volúmenes aleatorios. Con los parámetros de frecuencia de la expresión de sonido fijas un "rango de voz" para el efecto de ruido.

![Ruido](/static/types/sound/noise-wave.png)

## Duración

El sonido se reproduce durante un tiempo determinado. Se fija como un número de milisegundos (**ms**).

## Volumen

El volumen controla lo fuerte (la amplitud) que suena el sonido. El sonido puede empezar con un volumen y terminar con otro. Puede empezar fuerte y terminar suave, o al revés. El control de volumen tiene puntos de inicio y de fin que se pueden subir y bajar. Agárralos y desplázalos hacia arriba o hacia abajo.

### De alto a bajo

![Volumen de alto a bajo](/static/types/sound/volume-hilo.png)

### De bajo a alto

![Volumen de bajo a alto](/static/types/sound/volume-lohi.png)

### Volumen constante

![Volumen constante](/static/types/sound/volume-constant.png)

## Frecuencia

La frecuencia indica lo rápido que se repite una onda: desde la línea cero hasta la cresta, bajando hasta el valle y de vuelta a la línea cero. Si esto ocurre 1000 veces por segundo, la frecuencia es de 1000 oscilaciones por segundo y se mide en la unidad hercio (1000 Hz). La frecuencia del sonido en un momento dado es su _tono_ actual. Las notas musicales y las partes de la voz son frecuencias distintas que duran poco tiempo dentro de un sonido.

Una expresión de sonido tiene una frecuencia inicial y una final. La frecuencia puede empezar baja y terminar alta, empezar alta y terminar baja, o mantenerse igual durante todo el sonido.

### De alta a baja

![Frecuencia de alta a baja](/static/types/sound/freq-hilo.png)

### De baja a alta

![Frecuencia de baja a alta](/static/types/sound/freq-lohi.png)

### Efecto

Los efectos añaden pequeños cambios a la forma de onda, pero pueden cambiar mucho cómo la oyen quienes escuchan. Hay algunos efectos que puedes aplicar a un sonido.

* **Tremolo**: añade ligeros cambios de volumen a la expresión de sonido.
>![Ajuste del efecto trémolo](/static/types/sound/effect-tremolo.png)
* **Vibrato**: añade ligeros cambios de frecuencia a la expresión de sonido.
>![Ajuste del efecto vibrato](/static/types/sound/effect-vibrato.png)
* **Warble**: parecido al vibrato, pero con oscilaciones más rápidas en los cambios de frecuencia.
>![Ajuste del efecto warble](/static/types/sound/effect-warble.png)

### Interpolación

La interpolación determina cómo hace la expresión de sonido los cambios de frecuencia o de volumen del sonido. Estos cambios pueden ser uniformes durante todo el sonido o más bien repentinos al principio.

* **Lineal**: la frecuencia cambia de forma uniforme durante todo el sonido.
>![Frecuencia de baja a alta](/static/types/sound/interp-linear.png)
* **Curva**: la frecuencia cambia más rápido al principio del sonido y se vuelve más lenta hacia el final.
>![Frecuencia de baja a alta](/static/types/sound/interp-curve.png)
* **Logarítmica**: la frecuencia cambia muy rápido justo al principio del sonido.
>![Frecuencia de baja a alta](/static/types/sound/interp-log.png)

## Véase también

[reproducir efecto de sonido](/reference/music/play-sound-effect),
[crear efecto de sonido](/reference/music/create-sound-effect)
