# Arena de bichos: ida y vuelta
### @hideReplaceMyCode true

## Introducción a la Arena de bichos @showdialog

¡Bienvenido a la 👾 **Arena de bichos** 👾, donde los bichos más listos luchan por la gloria!

Mira este video de introducción y después haz clic en OK.

![Introducción a la Arena de bichos](youtube:U_bcAht2o0A "Vídeo de introducción a la Arena de bichos")

## Algoritmo de ida y vuelta @showdialog

![Arena de bichos: ida y vuelta](/static/skillmap/bug-arena/back-and-forth.gif "Animación de un patrón de ida y vuelta")

💡 Has hecho bien eligiendo este algoritmo: ¡millones de cortacéspedes no pueden equivocarse! 🚜

Sigue estas instrucciones para programar el algoritmo de IA ✨ de tu bicho y que se mueva de un lado a otro de la pantalla.

## Elige la dirección

Nuestro bicho se mueve solo, ¡pero es importante que desde el principio vaya en la dirección correcta! 🗺️

Desde la categoría ``||hourOfAi:Bug AI||`` de la caja de herramientas, arrastra un bloque ``||hourOfAi:face towards 0||`` y ponlo dentro del bloque ``||hourOfAi:on start||``.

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
hourOfAi.doAfter(1000, function () {

})
```

```blocks
hourOfAi.onStart(function () {
    //@highlight
    hourOfAi.turnTowards(0)
})
```

## 🧱 Choca con la pared

En la ventana de juego 🖼️, haz clic en el botón **Practice**, abajo a la derecha.

Después elige **No Opponent** e **Infinite**.

¿Ves cómo tu bicho se mueve hacia la derecha? ¡Genial! 😊 Pero ¿qué pasa cuando tu bicho llega al otro lado de la pantalla?

Nada 🥺 Así que vamos a añadir código para cuando choque con una pared.

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra un bloque ``||hourOfAi:on bump wall||`` al área de trabajo; puedes soltarlo en cualquier sitio.

```blockconfig.local
hourOfAi.doAfter(1000, function () {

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

El bloque de giro ↩️ gira nuestro bicho un número de grados a partir de la dirección en la que mira ahora. Un número positivo ➕ gira en el sentido de las agujas del reloj y un número negativo ➖, en sentido contrario.

![Ángulo de giro](/static/skillmap/bug-arena/turn-angle.png "Ángulo de giro")

hint~

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
hourOfAi.onBumpWall(function () {
    //@highlight
    hourOfAi.turnBy(90)
})
```

## ⬇️ Muévete hacia abajo

Queremos girar nuestro bicho 90 grados para que mire hacia abajo ⤵️, dejar que avance un poco ⬇️ y luego girarlo otros 90 grados para que mire hacia el lado del que venía. ↩️

Para eso necesitamos un bloque que espere un tiempo determinado ⏱️ antes de volver a girar.

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra un bloque ``||hourOfAi:run after 1000 ms||`` y ponlo debajo del bloque ``||hourOfAi:turn 90||``.

~hint ¿Qué hace esto?

---

El bloque ``||hourOfAi:run after||`` ejecuta el código que tiene dentro después de esperar un tiempo determinado ⏳. Aquí esperamos 1 segundo, es decir, 1000 milisegundos (ms), antes de volver a girar.

hint~

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
hourOfAi.onBumpWall(function () {
    hourOfAi.turnBy(90)
    //@highlight
    hourOfAi.doAfter(1000, function () {
 
    })
})
```

## ↩️ Ahora date la vuelta

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra otro bloque ``||hourOfAi:turn 90||`` y ponlo dentro del bloque ``||hourOfAi:run after||``.

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
hourOfAi.onBumpWall(function () {
    hourOfAi.turnBy(90)
    hourOfAi.doAfter(1000, function () {
        //@highlight
        hourOfAi.turnBy(90)
    })
})
```

## 🚜 ¡A cortar el césped!

Vamos a probar nuestro algoritmo de IA y ver qué tal funciona. 💫

Mira la 🕹️ ventana de juego. ¿Qué pasa? 

Nuestro bicho va de un lado a otro, ¡pero siempre por el borde de arriba de la pantalla! ➡️⬅️

¿Cómo conseguimos que nuestro bicho vaya bajando ⬇️ cada vez más para cubrir toda la arena?

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

## Crea una variable

Tenemos que cambiar la dirección hacia la que gira nuestro bicho cada vez que choca con una pared. Primero gira a la derecha ➡️ (90 grados), luego tiene que girar a la izquierda ⬅️ (-90 grados), y así sucesivamente, una y otra vez.

Para eso, primero creamos una variable.

Abre la categoría ``||Variables:Variables||`` de la caja de herramientas y haz clic en el botón **Crear una variable...**.  

Llama a la variable **angle** y haz clic en OK.

~hint ¿Qué es una variable?

---

Una **variable** es como un recipiente 🪣 que guarda un valor. Las variables tienen nombre para que puedas usarlas fácilmente en tu programa. Y el valor de una variable puede cambiar.

hint~

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

## Fija el valor de la variable

Desde la categoría ``||Variables:Variables||``, arrastra un bloque ``||Variables:fijar angle a 0||`` dentro del bloque ``||hourOfAi:on start||``.

Escribe **-90** como valor de la variable angle, en lugar del **0**.

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
let angle = 0
hourOfAi.onStart(function () {
    hourOfAi.turnTowards(0)
    //@highlight
    angle = -90
})
```
## Cambia el valor de la variable al chocar con la pared

Desde la categoría ``||Variables:Variables||``, arrastra otro bloque ``||Variables:fijar angle a 0||`` y ponlo arriba del todo dentro del bloque ``||hourOfAi:on bump wall||``.

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
hourOfAi.onBumpWall(function () {
    //@highlight
    angle = 0
    hourOfAi.turnBy(90)
    hourOfAi.doAfter(1000, function () {
        hourOfAi.turnBy(90)
    })
})
```

## Multiplica por -1

Para cambiar entre 90 y -90 grados una y otra vez, multiplicamos por -1.

Desde la categoría ``||Math:Matemáticas||`` de la caja de herramientas, arrastra un bloque de ``||Math:multiplicación||`` y ponlo dentro del bloque ``||Variables:fijar angle a||``, en lugar del **0**.

Desde la categoría ``||Variables:Variables||``, arrastra un bloque ``||Variables:angle||`` y ponlo dentro del bloque de ``||Math:multiplicación||``, en lugar del primer **0**.

Escribe **-1** como segundo valor del bloque de ``||Math:multiplicación||``.

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
hourOfAi.onBumpWall(function () {
    //@highlight
    angle = angle * -1
    hourOfAi.turnBy(90)
    hourOfAi.doAfter(1000, function () {
        hourOfAi.turnBy(90)
    })
})
```

## Ángulo de giro

Ahora vamos a cambiar nuestros giros de 90 grados por nuestra variable ``||Variables:angle||``.

Desde la categoría ``||Variables:Variables||``, arrastra dos bloques ``||Variables:angle||`` y pon uno en cada bloque ``||hourOfAi:turn||``, en lugar de los **90** grados.

```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
hourOfAi.onBumpWall(function () {
    angle = angle * -1
    //@highlight
    hourOfAi.turnBy(angle)
    hourOfAi.doAfter(1000, function () {
        //@highlight
        hourOfAi.turnBy(angle)
    })
})
```

## 🎉 ¡Buen trabajo! 🎉

Prueba otra vez tu juego en la 🕹️ ventana de juego.

¡Mueve el control deslizante **SPEED** hacia la derecha ➡️ y mira cómo tu bicho va de un lado a otro llenando la pantalla de un color precioso!

👏 ¡Bien hecho! Has programado un algoritmo de IA ✨ muy listo que pasará por encima de tus rivales en la Arena de bichos como un cortacésped 🍃.

¡Ahora sigue con la 🏰 Batalla en la torre, donde desafiarás a tus bichos rivales!
```blockconfig.local
hourOfAi.doAfter(1000, function () {

})
```

```blocks
let angle = 0
hourOfAi.onStart(function () {
    hourOfAi.turnTowards(0)
    angle = -90
})
hourOfAi.onBumpWall(function () {
    angle = angle * -1
    hourOfAi.turnBy(angle)
    hourOfAi.doAfter(1000, function () {
        hourOfAi.turnBy(angle)
    })
})
```

```template
hourOfAi.onStart(function () {
	
})
```

```package
bug-arena=github:riknoll/bug-arena
```
