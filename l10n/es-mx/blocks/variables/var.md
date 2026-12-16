# Variables

Un programa siempre trabaja con información. La información o los datos que necesita un programa se guardan en algún lugar de la memoria de una computadora. La memoria de una computadora está organizada para que los datos guardados se puedan encontrar mediante una dirección. Una dirección es un número que indica en qué lugar de la memoria están los datos que el programa quiere usar.

Para un programa es muy incómodo usar un número de dirección para leer y guardar datos. Por eso los programas usan *variables*. Una variable representa el lugar de la memoria donde están guardados los datos. Se llama variable porque los datos que representa cambian (varían) cuando el programa guarda algo nuevo en ella. Cuando creas una variable nueva en tu programa, reservas un sitio en la memoria para unos datos que tu programa quiere crear, copiar o comprobar más adelante.

Las variables tienen un nombre, un [tipo](/types) y un valor:

* *nombre* - cómo quieres llamar a la variable
* *tipo* - la clase de datos que puede guardar una variable
* *valor* - lo que se guarda en la variable (los datos)

### ~ hint

Si quieres, puedes usar los nombres de variable por defecto de los bloques. Pero es mejor usar nombres que describan lo que guarda la variable. Para cambiar el nombre de una variable en el editor, elige la flecha hacia abajo junto a la variable y haz clic en "nueva variable...".

### ~

## Instrucción `let`

Usa la instrucción de variable del editor de bloques para crear una variable, y el operador de [asignación](/blocks/variables/assign) para guardar algo en ella. A esto se le llama *declarar* una variable.

Por ejemplo, este código guarda el número `2` en la variable `x`:

```block
let x = 2;
```

Así defines una variable en el editor de bloques:

1. Haz clic en `Variables`.

2. Cambia el nombre por defecto de la variable si quieres.

3. Arrastra un tipo de bloque al lado derecho del [operador de asignación](/blocks/variables/assign) y haz clic en la flecha hacia abajo para cambiar el nombre de la variable.

Cuando creas o declaras una variable en el código, usa la instrucción ```let```. Se ve así:

```typescript
let percent = 50;
```

### #letexample

### Leer valores de variables

Una vez definida una variable, simplemente usa su nombre siempre que necesites lo que está guardado en ella.

#### #readvariableexample

```block
let count = 10
let half = count / 2
```

### Actualizar valores de variables

Para cambiar el contenido de una variable, usa el operador de asignación.

#### #updatevariableexample

```block
let count = 10
if (count < 20) {
    count = 20
}
```

### ¿Por qué usar variables?

Si quieres guardar datos y cambiarlos más tarde en algún lugar de tu programa, necesitas una variable.

#### #whyusevariablesexample

### Variables locales

Las variables locales solo se pueden usar dentro de la función o del bloque de código donde se han definido.

Aquí, la variable `index` solo existe dentro del bloque **para**. La variable `looping` existe tanto fuera como dentro del bloque **para**.

#### #localvariableexample

```block
let looping = true;
for (let index = 0; index <= 10; index++) {
    if (index == 10) {
        looping = false;
    }
}
```

## Véase también

[Operador de asignación](/blocks/variables/assign), [Operador de cambio](/blocks/variables/change)
