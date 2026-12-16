# Bloque de JavaScript

JavaScript es un lenguaje muy potente; tanto, que algunas ideas de JavaScript no se pueden mostrar con bloques. Cuando PXT encuentra un trozo de código que no se puede convertir en bloques, crea en su lugar un bloque gris de JavaScript para conservarlo. Estos bloques se vuelven a convertir en el JavaScript original en cuanto cambias de nuevo al editor de texto.

```block
for (let index = 0; index <= 5; index++) {
    let x = fibonacci(index);
}

function fibonacci(n: number): number {
    if (n === 0 || n === 1) {
        return 1;
    }

    return fibonacci(n - 1) + fibonacci(n - 2);
}
```

El código de los bloques de JavaScript no se puede editar, pero los bloques en sí se pueden mover, copiar, pegar y borrar como cualquier otro bloque.

## ¿Cómo consigo código JavaScript que se convierta sin bloques grises?

La forma más fácil de escribir código que se convierta bien en bloques es escribirlo con bloques y luego pasarlo a JavaScript. Muchos bloques tienen una estructura muy concreta en su código JavaScript que hay que seguir para que se conviertan correctamente. Si una parte de tu código no se convierte, mira el bloque que esperabas y el JavaScript que genera ese bloque.

Por ejemplo, un bucle for tiene que tener esta estructura para convertirse en un bloque:

```typescript
for (let x = 0; x <= 5; x++) {
}
```

Los siguientes ejemplos no se pueden representar con bloques:

```typescript-ignore
// La condición debe ser < o <= con una variable a la izquierda
for (let x = 0; x > -1; x++) {
}

// La variable de la condición y del incremento debe ser la misma que la variable declarada
for (let x = 0; x <= 5; y++) {
}

// Die deklarierte Variable muss auf 0 initialisiert sein
for (let x = 2; x <= 5; x++) {
}

// Las tres partes del bucle deben estar presentes
for (;;) {
}
```

Intenta que el JavaScript se parezca lo más posible al bloque que quieres.
