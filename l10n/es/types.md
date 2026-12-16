# Tipos

Un *tipo* se refiere a una clase de datos y a las operaciones permitidas con esos datos. Para @boardname@ se admiten los siguientes tipos integrados:

## Tipos básicos (primitivos) #primitives

* **[Número](/types/number)**: un número entero (32 bits con signo)
* **[Cadena](/types/string)**: una secuencia de caracteres
* **[Booleano](/types/boolean)**: verdadero o falso

## Tipos complejos #complex

* **[Arreglo](/types/array)**: una lista de elementos de un tipo primitivo

## Funciones

* **[Función](types/function)**: código que puedes reutilizar en cualquier parte de un programa 

## Imágenes y sprites #custom

* **[Imagen](/types/image)**: filas y columnas de píxeles de colores que forman una imagen
* **[Sprite](/types/sprite)**: un objeto con el que se coloca y se mueve una imagen

## Datos personalizados

Con TypeScript puedes crear tus propias clases de datos.

```typescript
class Foo {
    public bar: number;
    baz() {

    }
}
```
