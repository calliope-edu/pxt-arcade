# Arena de bichos: cuadrados
### @hideReplaceMyCode true

## Introducción a la Arena de bichos @showdialog

¡Bienvenido a la 👾 **Arena de bichos** 👾, donde los bichos más listos luchan por la gloria!

Mira este video de introducción y después haz clic en OK.

![Introducción a la Arena de bichos](youtube:U_bcAht2o0A "Vídeo de introducción a la Arena de bichos")

## Algoritmo de cuadrados @showdialog

![Arena de bichos: cuadrados](/static/skillmap/bug-arena/squares.gif "Animación de un patrón de cuadrados")

¡Gran elección de algoritmo de IA ✨: con él seguro que arrinconas a la competencia 🟨!

Vamos a programar tu bicho para que se mueva por la pantalla y pinte la arena siguiendo un patrón de cuadrados.

## Elige la dirección

Nuestro bicho se mueve solo, ¡pero es importante que desde el principio vaya en la dirección correcta! 🗺️

Desde la categoría ``||hourOfAi:Bug AI||`` de la caja de herramientas, arrastra el bloque ``||hourOfAi:face towards 0||`` y ponlo dentro del bloque ``||hourOfAi:on start||``.

~hint ¿Qué hace esto?

---

``||hourOfAi:Face towards||`` gira tu bicho para que mire hacia un ángulo concreto (en grados), donde:
- 0 = derecha
- 90 = abajo
- 180 = izquierda
- 270 = arriba

![Face towards en grados](/static/skillmap/bug-arena/degrees.png "face towards en grados")

Así que primero nuestro bicho irá hacia el borde derecho de la pantalla.

hint~

```blockconfig.local
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
    	
    }
})
```

```blocks
hourOfAi.onStart(function () {
    //@highlight
    hourOfAi.turnTowards(0)
})
```

## Choca con la pared

En la ventana de juego 🖼️, haz clic en el botón **Practice**, abajo a la derecha.

Después elige **No Opponent** e **Infinite**.

¿Qué pasa cuando tu bicho llega al otro lado de la pantalla?

¡Oh, oh! ¡Se queda atascado! 🔄

Vamos a programar qué tiene que pasar cuando choque con una pared. 🧱

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra un bloque ``||hourOfAi:on bump wall||`` al área de trabajo; puedes soltarlo en cualquier sitio.

```blockconfig.local
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
    	
    }
})
```

```blocks
hourOfAi.onBumpWall(function () {

})
```

## Gira 90 grados

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra un bloque ``||hourOfAi:turn 90||`` y ponlo dentro del bloque ``||hourOfAi:on bump wall||``.
<br/>
<br/>

~hint ¿Qué hace turn 90?

---

El bloque de giro ↩️ gira nuestro bicho un número de grados. Un número positivo ➕ gira en el sentido de las agujas del reloj y un número negativo ➖, en sentido contrario.

![Ángulo de giro](/static/skillmap/bug-arena/turn-angle.png "Ángulo de giro")

Aquí lo dejamos en 90 grados, porque queremos que nuestro bicho gire exactamente un ángulo recto en la esquina de la pantalla.

hint~

```blockconfig.local
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
    	
    }
})
```

```blocks
hourOfAi.onBumpWall(function () {
    //@highlight
    hourOfAi.turnBy(90)
})
```

## ¡Busca errores! 🐞

Vamos a probar nuestro algoritmo y ver si nuestro bicho se mueve en cuadrado. 🟨

¿Qué pasa en la ventana de juego 🖼️ cuando nuestro bicho ha recorrido los 4 lados de la arena?

¡Vaya! ¡Sigue dando vueltas por el mismo cuadrado! ⏹️

¿Cómo conseguimos que nuestro bicho se mueva en cuadrados concéntricos para que llene toda la pantalla?

~hint ¿Qué significa concéntrico?

---

Se llaman **concéntricas** las formas que encajan unas dentro de otras, igual que una diana 🎯 está formada por varios círculos concéntricos.

hint~

```blockconfig.local
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
    	
    }
})
```

## ¿Cuándo girar?

Antes de girar, nuestro bicho tiene que comprobar si está sobre una parte de la pantalla que ya está pintada con su propio color 🎨.

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra el grupo de bloques ``||hourOfAi:every 500 ms||`` al área de trabajo; puedes soltarlo en cualquier sitio.

~hint ¿Qué hace esto?

---

El bloque ``||hourOfAi:every 500 ms||`` ejecuta una y otra vez el código que tiene dentro después de un intervalo de tiempo ⏱️; aquí, cada 500 milisegundos (ms), o sea, cada medio segundo. El bloque ``||hourOfAi:distance to my color||`` da la distancia en píxeles desde la parte delantera de nuestro bicho hasta su propio color 🎨. Si la distancia es 0, ¡nuestro bicho está sobre su propio color!

hint~

```blockconfig.local
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
    	
    }
})
```

```blocks
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {

    }
})
```

## Gira a la derecha

Cuando la distancia entre nuestro bicho y su propio color sea 0, tiene que girar a la derecha. ↩️

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra un bloque ``||hourOfAi:turn 90||`` y ponlo dentro del bloque ``||Logic:si entonces||``.

```blockconfig.local
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
    	
    }
})
```

```blocks
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
        //@highlight
        hourOfAi.turnBy(90)
    }
})
```

## 🎉 ¡Buen trabajo! 🎉

Prueba otra vez tu juego abajo, en la 🕹️ ventana de juego.

¡Mueve el control deslizante **SPEED** hacia la derecha ➡️ y mira cómo tu bicho pinta cuadrados perfectos! 🟨🟦🟩

¡Buen trabajo! 👍 ¡Has programado un algoritmo de IA ✨ muy listo que acorralará a tus rivales en la Arena de bichos!

¡Ahora sigue con la 🏰 Batalla en la torre, donde desafiarás a tus bichos rivales!
```blockconfig.local
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
    	
    }
})
```

```blocks
hourOfAi.onStart(function () {
    hourOfAi.turnTowards(0)
})
hourOfAi.onBumpWall(function () {
    hourOfAi.turnBy(90)
})
hourOfAi.every(500, function () {
    if (hourOfAi.distanceToColor(ColorType.MyColor) == 0) {
        hourOfAi.turnBy(90)
    }
})
```

```template
hourOfAi.onStart(function () {
	
})
```

```package
bug-arena=github:riknoll/bug-arena
```
