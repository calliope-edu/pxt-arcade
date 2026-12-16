# Cadena

Una *cadena* (string) es una secuencia de caracteres. 

## #intro

Un tipo cadena es más complejo que un [número](/types/number) o un [booleano](/types/boolean). Además de sus caracteres, una cadena contiene información sobre su longitud, y puedes cambiar cada uno de sus caracteres mediante un índice. Las cadenas se pueden dividir en cadenas más pequeñas o unir para formar cadenas más grandes.

Las cadenas pueden contener letras, números, signos de puntuación y otros caracteres especiales. También pueden contener caracteres de distintos idiomas.

``"abcdefg1234*?!"``

Una [variable](/blocks/variables/var) de cadena se declara [asignando](/blocks/variables/assign) un valor de cadena a una variable:

```block
let myString = "My nice new string is here!"
```

Las cadenas tienen operaciones con las que puedes cambiarlas o trabajar con partes de ellas.

```blocks
let myString = "My nice new string is here!"
// make a smaller string
let mySmallString = myString.substr(0, myString.indexOf("g") + 1)
```

## Crear una variable de cadena #create

```block
let greeting = "hello"
```

Así creas una variable que contiene una cadena:

1. Haz clic en `Variables` (en la barra de herramientas).
2. Haz clic en **Crear una variable...**.
3. Elige un nombre para tu variable, por ejemplo "greeting", escríbelo y haz clic en **Aceptar**.
4. Arrastra el nuevo bloque de variable a tu código.
5. Haz clic en ``Texto`` (en la barra de herramientas) y busca el bloque `" "`.
6. Haz clic en `" "` y escribe una cadena como `hello`.

Tu código debería verse más o menos así:

```block
let greeting = "hello"
```

## #examples

## #custom

## Véase también #seealso
 
[número](/types/number)
