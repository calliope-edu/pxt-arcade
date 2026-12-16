# Calliope mini

Pines del Calliope mini 3 (nRF52833) en MakeCode Arcade. Los encontrarás en los bloques de "Pins".

| Pin | nRF52833 | Función |
|---|---|---|
| P0, P1, P2 (`pins.PAD0` … `pins.PAD2`) | P0.02, P0.03, P0.04 | analógico, PWM, táctil |
| P3 (`pins.PAD3`) | P1.03 | digital, PWM, táctil |
| C4 | P0.28 | analógico, PWM (matriz de LED, columna 1) |
| C5 | P0.14 | botón A |
| C6 | P1.05 | digital, PWM (matriz de LED, columna 4) |
| C7 | P0.11 | digital, PWM (matriz de LED, columna 2) |
| C10 | P0.30 | analógico, PWM (matriz de LED, columna 5) |
| C11 | P0.23 | botón B |
| C16 | P0.29 | analógico, PWM (Grove A1 RX) |
| C18 | P0.31 | analógico, PWM (matriz de LED, columna 3) |

C8, C9, C12 a C15, C17, C19 y C20 los usa el GameKit para la pantalla, los botones y Jacdac, así que no están disponibles.

En JavaScript, P0 a P3 se llaman `pins.PAD0` a `pins.PAD3` (como en la asignación de pines del Calliope), y en los bloques "P0" a "P3". Si escribes `pins.P0`, se añade automáticamente la extensión "edge-connector" del micro:bit.

```blocks
forever(function () {
    pins.PAD0.digitalWrite(!pins.C5.digitalRead())
})
```

## Véase también

[Modo multijugador Jacdac](/reference/jacdac-multiplayer)

```package
calliope-mini
```
