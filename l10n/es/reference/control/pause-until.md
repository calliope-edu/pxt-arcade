# pause Until

Pausa una parte del programa durante un número de milisegundos.

```sig
control.pause(400)
```

Cuando el código de un bloque llega a un ``||control:pause until||``, espera el tiempo que indiques. El código
de bloques como ``||loops:para siempre||`` y ``||control:ejecutar en paralelo||`` sigue funcionando mientras el código de otro
bloque espera en un ``||control:pausa||``.

## Parámetros

* **ms**: el [número](/types/number) de milisegundos que quieres hacer la pausa. 100 milisegundos = 1/10 de segundo y 1000 milisegundos = 1 segundo.

## Ejemplo #example

Escribe los cinco primeros números naturales en la consola, pero espera medio segundo entre cada escritura.

```blocks
for (let i = 0; i < 5; i++) {
    console.logValue("naturals", i + 1)
    control.pauseUntil(500)
}
```

## Véase también #seealso

[mientras](/blocks/loops/while), [para](/blocks/loops/for),
[para siempre](/reference/loops/forever)
