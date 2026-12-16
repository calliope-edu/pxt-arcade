# Lenguaje de bloques

### @description Construcciones del lenguaje para el editor de bloques.

## #blocksbase

Los bloques encajan unos con otros para formar el programa que ejecutará tu @boardname@. Los bloques pueden ser eventos (pulsar botones, agitar, ...) o tienen que ir dentro de un evento para ejecutarse. El evento [al iniciar](/blocks/on-start) se ejecuta primero.

## Bloques

```namespaces
for (let i = 0;i<5;++i) {}
if (true){}
let x = 0;
```

## Objetos integrados #builtins

```namespaces
Math.randomRange(0,5);
"".compare("");
[0].push(0);
```

## Véase también

[Lógica](/blocks/logic), [Bucles](/blocks/loops), [Variables](/blocks/variables), [Matemática](/reference/math), [Texto](/reference/text), [Arreglos](/reference/arrays)

[al iniciar](/blocks/on-start), [Bloques de JavaScript](/blocks/javascript-blocks), [Bloques personalizados](/blocks/custom)