# restringir

Se asegura de que el valor de un número que indicas no sea menor ni mayor que otros dos números.

```sig
Math.constrain(0,0,0)
```

Un valor se *restringe*, o limita, a un rango comprobando su valor con dos números límite. Un límite fija el valor más bajo que debe tener el número comprobado. El otro número fija el valor más alto que puede tener.

Si el valor comprobado está dentro del rango de esos dos límites, se devuelve el propio valor. Si el valor está fuera del rango, el valor devuelto es el número límite que está más cerca del valor comprobado.

Así, si `15` se restringe a un rango de `6` a `10`, entonces `Math.constrain(15, 6, 10)` devuelve `10`. Si `3` se restringe al mismo rango, `Math.constrain(3, 6, 10)` devuelve `6`. Y, claro, un valor de `7` restringido entre `6` y `10` se queda en `7`.

## Parámetros

* **value**: un [número](/types/number) que se comprueba para ver si está dentro de un rango.
* **low**: el límite inferior del rango con el que se comprueba **value**.
* **high**: el límite superior del rango con el que se comprueba **value**.

## Devuelve

* un [número](/types/number) que es un valor limitado al rango de números de **low** a **high**.

## Ejemplo #example

Mantén el valor deseado dentro de un rango realista de `50` a `100`.

```block
let desired = 155
let realistic = Math.constrain(desired, 50, 100)
```

## Véase también

[ajustar intervalo](/reference/math/map)
