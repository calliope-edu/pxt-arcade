# Componer sonidos

Un sonido, o quizás algo de música, lo compones juntando tonos uno detrás de otro.

## Notas musicales

Una _nota_ es un tono que se reconoce como parte de la música. Una nota tiene un nombre como '**C**' (do). Una nota se toca
durante un tiempo determinado que se llama su _duración_.

En tu @boardname@, una nota suena en el altavoz enviando una señal con una _frecuencia_ determinada, medida en [hercios](http://wikipedia.org/Hertz). La frecuencia indica lo rápido que algo vibra en un segundo. Si golpeas una campana hecha
para la nota '**A**' (la), vibra a 440 hercios (440 veces por segundo). Así que las notas son simplemente frecuencias determinadas
que tienen nombres especiales.

Antiguamente, la música nacía de sonidos que resultaban agradables. Los sonidos se tocaban en madera, cuerdas, metal y pieles.
Esos sonidos recibieron nombres y se convirtieron en lo que hoy conocemos como notas musicales. Las notas recibieron nombres para poder
escribirlas y recordar más tarde cómo volver a tocarlas.

## ¿Cómo se llaman las notas?

Las notas básicas tienen nombres formados por las primeras letras del alfabeto (en notación inglesa). Son:

``|A|``, ``|B|``, ``|C|``, ``|D|``, ``|E|``, ``|F|``, ``|G|``

(A = la, B = si, C = do, D = re, E = mi, F = fa, G = sol)

Hay más notas que se llaman como las notas básicas pero que llevan partes extra en el nombre: _sostenido_ (sharp) y _bemol_ (flat). Estas otras
notas son solo un poco distintas de las básicas y tienen frecuencias algo más altas o más bajas que la
nota básica. ¡Esto hace la música un poco más complicada, pero también mucho más interesante!

Algunas de estas otras notas son así:

``|C#|``, ``|Eb|``

Cuando se escribe una pieza musical corta o incluso una canción entera, se llama [partitura](https://wikipedia.org/wiki/Sheet_music).

## Sonidos y música en el código

Claro, no podemos usar notas escritas en nuestro código. Pero podemos crear música de otra forma. Para ello
juntamos nombres de notas en una [cadena](/types/string). Nuestras notas están hechas de letras, símbolos y
números. Las notas juntas se ven así en nuestro código:
```block
"E3:3 R:1 D#:3 R:1 D:4 R:1 C#:8"
```

No es un idioma extraterrestre, sino una serie de notas con su duración. Una sola
nota tiene la forma **nota : duración** o ``C:2``. Esto significa: toca la nota '**C**' durante **2** pulsos.
Las notas van una detrás de otra, separadas por un _espacio_, como en ``"B:2 C#:6"``. Si una
nota debe sonar **4** pulsos, no tienes que poner la duración (una nota de 4 pulsos se llama _redonda_).
Escribe simplemente algo como ``"E"`` sin dos puntos (quita el ``':'``) y sin duración.

Quizás te des cuenta de que la cadena tiene un ``R:1``. La '**R**' significa _silencio_ (rest), aquí un silencio de un pulso.
Un silencio es un tiempo sin sonido.


### ~hint

#### Duración

El tiempo que se toca una nota (duración) se mide en _pulsos_. El valor por defecto de
_pulsos por minuto_ (bpm) en la música es 120 bpm, es decir, medio segundo por pulso. Una nota _redonda_ dura
4 pulsos y una _negra_ solo un pulso.

### ~

## Ejemplo

Compón las primeras notas de la 5.ª sinfonía de Beethoven.

```blocks
let beet5 = "G:1 G:1 G:1 Eb F:1 F:1 F:1 D"
```

## Véase también

[Tempo](https://wikipedia.org/wiki/Tempo)
