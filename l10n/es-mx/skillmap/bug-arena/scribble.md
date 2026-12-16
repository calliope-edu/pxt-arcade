# Arena de bichos: garabatos
### @hideReplaceMyCode true

## Introducción a la Arena de bichos @showdialog

¡Bienvenido a la 👾 **Arena de bichos** 👾, donde los bichos más listos luchan por la gloria!

Mira este video de introducción y después haz clic en OK.

![Introducción a la Arena de bichos](youtube:U_bcAht2o0A "Vídeo de introducción a la Arena de bichos")

## Algoritmo aleatorio @showdialog

![Arena de bichos: aleatorio](/static/skillmap/bug-arena/random.gif "Animación de un patrón aleatorio")

¡Buena elección de algoritmo: que reine el caos! 🤪

En este tutorial vamos a programar el algoritmo de IA ✨ de nuestro bicho para que se mueva por la pantalla siguiendo patrones aleatorios 𖡎.

## ¿Cuándo girar? 

Queremos que nuestro bicho gire hacia otra dirección cada 5 segundos. Para eso usamos un bloque de intervalo de tiempo. 🕓

Desde la categoría ``||hourOfAi:Bug AI||`` de la caja de herramientas, arrastra un bloque ``||hourOfAi:every 5000 ms||`` al área de trabajo; puedes soltarlo en cualquier sitio.

![Arrastrar y soltar bloques](/static/skillmap/bug-arena/dragdrop.gif "Animación: arrastrar y soltar bloques")

~hint ¿Qué hace esto?

---

El bloque ``||hourOfAi:every 5000 ms||`` ejecuta una y otra vez el código que tiene dentro después de un intervalo de tiempo en milisegundos (ms) 🕓; aquí, cada 5000 ms, o sea, cada 5 segundos.

hint~

Haz clic en la bombilla 💡 si necesitas ayuda, o haz clic en **Siguiente** para continuar.

```blockconfig.local
hourOfAi.every(5000, function () {

})
randint(-180, 180)
```

```blocks
hourOfAi.every(5000, function () {

})
```

## ¡Haz que tu bicho gire!

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra un bloque ``||hourOfAi:turn 90||`` y ponlo dentro del bloque ``||hourOfAi:every 5000 ms||``.
<br/>
<br/>

~hint ¿Qué hace turn 90?

---

El bloque de giro ↩️ gira nuestro bicho un número de grados a partir de la dirección en la que mira ahora. Un número positivo ➕ gira en el sentido de las agujas del reloj y un número negativo ➖, en sentido contrario.

![Ángulo de giro](/static/skillmap/bug-arena/turn-angle.png "Ángulo de giro")

hint~

```blockconfig.local
hourOfAi.every(5000, function () {

})
randint(-180, 180)
```

```blocks
hourOfAi.every(5000, function () {
    //@highlight
    hourOfAi.turnBy(90)
})
```

## 🎲 Elige un número aleatorio

Cada 5 segundos, nuestro bicho tiene que girar hacia otra dirección aleatoria.

Desde el cajón ``||Math:Matemáticas||`` de la caja de herramientas, arrastra un bloque ``||Math:elegir al azar||`` y ponlo dentro del bloque ``||hourOfAi:turn||``, en lugar del **90**.
<br/>
<br/>

~hint ¿Qué hace el número aleatorio?

---

El bloque ``||Math:elegir al azar||`` da un número aleatorio 🎲 entre un valor mínimo ⏬ y uno máximo ⏫. Aquí es un número aleatorio entre **-180** grados (en sentido contrario a las agujas del reloj) y **+180** grados (en el sentido de las agujas del reloj).

hint~

```blockconfig.local
hourOfAi.every(5000, function () {

})
randint(-180, 180)
```

```blocks
hourOfAi.every(5000, function () {
    //@highlight
    hourOfAi.turnBy(randint(-180, 180))
})
```

## 🔎 ¡Busca algunos errores!

Vamos a probar nuestro algoritmo para asegurarnos de que nuestro bicho hace lo que esperamos: ¡moverse siguiendo patrones aleatorios!

En la ventana de juego 🖼️, haz clic en el botón **Practice**.

Después elige **No Opponent** e **Infinite**.

¿Tu bicho cambia de dirección cada 5 segundos? ¡Qué genial! 😎

```blockconfig.local
hourOfAi.every(5000, function () {

})
randint(-180, 180)
```

## 🧱 Choca con la pared

Ahora vamos a añadir código para que nuestro bicho gire ↩️ cuando choque con una pared.

Desde la categoría ``||hourOfAi:Bug AI||``, arrastra un bloque ``||hourOfAi:on bump wall||`` al área de trabajo; puedes soltarlo en cualquier sitio.

Ahora arrastra otro bloque ``||hourOfAi:turn 90||`` y ponlo dentro del bloque ``||hourOfAi:on bump wall||``.

```blockconfig.local
hourOfAi.every(5000, function () {

})
randint(-180, 180)
```

```blocks
hourOfAi.onBumpWall(function () {
    hourOfAi.turnBy(90)
})
```

## Gira al azar

Aquí también queremos que nuestro bicho gire hacia una dirección aleatoria, así que volvemos a usar el 🎲 número aleatorio.

Desde el cajón ``||Math:Matemáticas||`` de la caja de herramientas, arrastra otro bloque ``||Math:elegir al azar||`` y ponlo dentro del bloque ``||hourOfAi:turn||``, en lugar del **90**.

```blockconfig.local
hourOfAi.every(5000, function () {

})
randint(-180, 180)
```

```blocks
hourOfAi.onBumpWall(function () {
    //@highlight
    hourOfAi.turnBy(randint(-180, 180))
})
```

## 🎉 ¡Buen trabajo! 🎉

Prueba otra vez tu juego en la 🕹️ ventana de juego.

¡Mueve el control deslizante **SPEED** hacia la derecha ➡️ y mira cómo tu bicho pinta unos preciosos 🌈 y locos patrones de colores!

¡Buen trabajo! 👍 Has programado un algoritmo de IA ✨ muy listo que confundirá a tus rivales en la Arena de bichos.

¡Ahora sigue con la 🏰 Batalla en la torre, donde desafiarás a tus bichos rivales!
```blockconfig.local
hourOfAi.every(5000, function () {

})
randint(-180, 180)
```

```blocks
hourOfAi.every(5000, function () {
    hourOfAi.turnBy(randint(-180, 180))
})
hourOfAi.onBumpWall(function () {
    hourOfAi.turnBy(randint(-180, 180))
})
```

```template
hourOfAi.onStart(function () {
	
})
```

```package
bug-arena=github:riknoll/bug-arena
```
