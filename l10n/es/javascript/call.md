# Llamar a una función

La forma más sencilla de empezar con tu @boardname@ en JavaScript es llamar a una de las funciones de JavaScript integradas de la @boardname@. Igual que los bloques están organizados en categorías/cajones, las funciones de la @boardname@ están organizadas en espacios de nombres (namespaces).

```typescript-ignore
Math.abs(-1)
```

### ~ hint

#### Funciones en un espacio de nombres

Si quieres ver todas las funciones del espacio de nombres `Math`, escribe `Math` seguido de `.` y aparecerá una lista con todas las funciones.

### ~

## ¡Paréntesis de apertura y de cierre, por favor!

Siempre que quieras llamar a una función, escribe el nombre de la función seguido de `(` y terminando con `)`. Entre el paréntesis de apertura y el de cierre van los argumentos de la función:

```typescript-ignore
Math.min(1, 2)
```

Un paréntesis de apertura sin el paréntesis de cierre es un error de sintaxis:

```typescript-ignore
Math.min(
```

Si una función no tiene argumentos, igualmente necesitas los paréntesis para llamarla.

## ¿Hay algún resultado para mí?

Muchas funciones devuelven un resultado que puedes usar más tarde en tu programa. Puede ser un número, una cadena de texto u otro tipo de datos.

```typescript-ignore
let greater = Math.max(5, 10)
```
