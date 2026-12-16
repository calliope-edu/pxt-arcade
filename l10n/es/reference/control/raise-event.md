# raise Event

Anuncia que ha pasado algo en un origen de eventos.

```sig
control.raiseEvent(0, 0)
```
Con ``||control:lanzar evento||`` anuncias que ha pasado algo con la placa o que ha ocurrido algo especial
en tu programa. Lo haces cuando otras partes de tu programa
deben enterarse.

Si has añadido a tu programa bloques [``||control:al evento||``](/reference/control/on-event),
el código que hay dentro se ejecuta cuando los números **src** y **value** coinciden con los de
``||control:lanzar evento||``. **src** indica de dónde viene el evento. Para ello eliges un número
que identifique, por ejemplo, un sensor o una situación especial de tu programa. Si quieres
anunciar que se está haciendo de noche, puedes poner por ejemplo **src** en `51` como número de origen
del sensor de luz. Es decir, para todo lo que quieras anunciar sobre el sensor de luz, lanzas
un evento con `51`.

En un solo origen (**src**) pueden ocurrir muchos eventos. Con el sensor de luz puedes anunciar
que se está haciendo más oscuro o más claro. Esa es la causa del evento, el **value**. Para el sensor
de luz (número de origen `51`) podrías definir dos eventos para **value**: `1` para más oscuro y `2` para más claro.

En el ejemplo del sensor de luz, le dices al programa que se está haciendo más oscuro:

```block
control.raiseEvent(51, 1)
```

## Parámetros

* **src**: el [número](/types/number) de identificación (el origen) de este evento, por ejemplo: `10`.
* **value**: un [número](/types/number) que indica cuál es la causa del evento, por ejemplo: `4`.

## Ejemplo #example

Registra dos eventos del origen `22`. Escribe en la consola cuando
se _lancen_ los eventos `0` y `1`.

```blocks
const myNotify = 22;

control.runInParallel(function() {
    for (let i = 0; i < 2; i++) {
        pause(1000);
        control.raiseEvent(myNotify, i);
    }
})

control.onEvent(myNotify, 0, () => {
    console.logValue("myNotify", 0)
})

control.onEvent(myNotify, 1, () => {
    console.logValue("myNotify", 1)
})
```

## Véase también #seealso

[al evento](/reference/control/on-event), [esperar evento](/reference/control/wait-for-event)
