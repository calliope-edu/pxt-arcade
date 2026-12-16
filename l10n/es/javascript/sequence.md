# Secuencias

Si llamas a una función después de otra, en orden, puedes hacer que el programa haga varias cosas una tras otra.

```typescript-ignore
hacerAlgo();
machAndereDinge();
```

## El punto y coma

En JavaScript, el punto y coma (;) sirve para terminar una instrucción. Pero en la mayoría de los casos el punto y coma es opcional y se puede omitir. Así que las dos secuencias de código de abajo son válidas:

```typescript-ignore
hacerAlgo()
machAndereDinge()
```

```typescript-ignore
hacerAlgo();
machAndereDinge();
```

## La instrucción vacía

En JavaScript existe la idea de una *instrucción vacía*: espacio en blanco seguido de un punto y coma en un lugar donde se espera una instrucción. Por eso, el código siguiente es un bucle infinito, seguido de una llamada a `hacerAlgo` que nunca se ejecuta:

```typescript-ignore
while(true) ;
hacerAlgo(); // ¡ESTA LÍNEA NUNCA SE EJECUTA!
```

### ~hint

#### Nada de instrucciones 'vacías'

Para evitar este problema, no permitimos que un programa contenga una instrucción vacía como la de arriba. Si de verdad quieres una instrucción vacía, tienes que usar llaves para marcar un bloque de instrucciones vacío:

```typescript-ignore
while(true) { }
hacerAlgo(); // ¡ESTA LÍNEA NUNCA SE EJECUTA!
```

### ~

[Lee más sobre el punto y coma en JavaScript](http://inimino.org/~inimino/blog/javascript_semicolons).
