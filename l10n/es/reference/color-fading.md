# pxt-color

## fijar paleta

Fija toda o parte de la paleta actual del juego mientras se ejecuta

@param palette los colores que se fijan
@param start [opcional] el índice a partir del cual se fijan los colores (por defecto: 0)
@param length [opcional] el número de colores que se copian (por defecto: todos)
@param pOffset [opcional] la posición de la paleta a partir de la cual se copia (por defecto: 0)

## fundido de paleta a paleta

Crea un fundido de una paleta a otra que dura el tiempo indicado

@param start la paleta inicial
@param end la paleta final
@param duration [opcional] cuánto tiempo debe durar (por defecto: 2 segundos)

## aplicar efecto de fundido

Aplica un efecto que cambia la paleta de colores de la pantalla.

@param duration cuánto tiempo debe durar el efecto (por defecto: 2 segundos)

## pausar hasta que termine el fundido actual

Hace una pausa hasta que termine el fundido actual. Es útil si quieres que un fundido empiece solo después de otro.

## borrar efecto de fundido

Quita el último efecto de fundido devolviendo la paleta al estado que tenía antes de ese efecto.

Fuente: [jwunderl/pxt-color](https://github.com/jwunderl/pxt-color/tree/v0.2.3) (v0.2.3)

```package
color-fading
```
