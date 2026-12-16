# pxt-button-combos

## Referencia

### On Button Combination

Añade una nueva combinación al juego.

Las combinaciones se representan con una cadena de caracteres en la que cada carácter es una pulsación de botón,
donde u=arriba, d=abajo, l=izquierda, r=derecha, a=A y b=B. Con `+` entre caracteres indicas
que se deben pulsar a la vez.

| Botón del control | Valor |
|---| ---|
| arriba | U |
| abajo | D |
| izquierda | L |
| derecha | R |
| A | A |
| B | B |

La serie "pulsa a, luego b, luego abajo y derecha a la vez" se
representa con la cadena "abd+r".

Cada combinación tiene que ser única; si añades un nuevo controlador para una combinación que ya se usa,
el controlador anterior se sobrescribe.

@param combo la cadena de la combinación: mira ejemplos en la combinación completa.
@param handler función que se ejecuta cuando se introduce la combinación.

### Button Ids

Una parte de una serie de botones. Se puede unir con otros botones en un texto con ``join``
para crear una serie completa para ``generateComboString``.

@param id el botón para el que se crea una cadena de caracteres

### Remove Combo

Quita una combinación que añadiste antes.

@param combo la combinación que se quita; el formato está en attachCombo.

### Set Combo Timeout

Fija cuánto tiempo puede pasar entre pulsaciones antes de que una combinación termine.

@param t tiempo máximo entre pulsaciones que todavía puede activar una combinación.

### Combo Trigger

Fija la condición para que se activen (se intenten) las combinaciones.

Por defecto es TriggerType.Continuous, con lo que en cada pulsación de botón
se intenta ejecutar una combinación.

### On Special Combination

Añade un nuevo evento que se ejecuta cuando se introduce un código especial.

El código especial de este evento es:
>arriba, arriba, abajo, abajo, izquierda, derecha, izquierda, derecha, B, A

@param handler evento que se ejecuta cuando se introduce el código.

Fuente: [jwunderl/pxt-button-combos](https://github.com/jwunderl/pxt-button-combos/tree/v0.0.24) (v0.0.24)

```package
pxt-button-combos
```
