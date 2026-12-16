# Continuar

Se salta el resto del código de un bucle y vuelve a empezar el bucle.

```block
while(true) {
    if (Math.randomRange(0, 10) > 5) {
        // salta el resto del bucle
        continue;
    }
    // mach irgendwas
}
```

Cuando un programa encuentra un **continuar** dentro de un bucle, se salta el resto del código del bucle desde el lugar del **continuar** hasta el final del bucle. El bucle no se detiene, sino que vuelve a ejecutarse. Si el bucle usa iteraciones (un contador o un índice), como un bucle [para](/blocks/loops/for), vuelve a empezar con la siguiente iteración.

## #examples

## Véase también #seealso

[romper](/blocks/loops/break)
