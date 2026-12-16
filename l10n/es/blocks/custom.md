# Bloques personalizados

Esta página es una breve introducción a cómo definir tus propios bloques en MakeCode.

## ¿Bloques personalizados? ¡No los encuentro en el editor!

Es cierto. Puedes definir tus propias funciones en JavaScript y convertirlas en bloques con unos comentarios especiales.

Cualquier función de JavaScript exportada se puede convertir en un bloque añadiendo un comentario `//% block`:

```typescript
namespace fun {
    /**
    * ¡Calcula la famosa sucesión de Fibonacci!
    */
    //% block
    export function fib(value: number): number {
        return value <= 1 ? value : fib(value - 1) + fib(value - 2);
    }
}
```

Hay varias opciones para controlar cómo se ven tus bloques. Generamos algunas en la plantilla para ayudarte. Para la guía completa, lee https://makecode.com/defining-blocks.

## Guardar bloques dentro de un proyecto

No pongas las definiciones de bloques directamente en `main.ts`, porque se mostrarán como bloques grises. En su lugar, sigue estos pasos para añadir un archivo nuevo, `custom.ts`, y pon todos los bloques en ese archivo.

Para añadir `custom.ts` a tu proyecto, haz lo siguiente:

* ve a JavaScript
* haz clic en la vista **Explorador** y despliégala
* haz clic en el `+` que acaba de aparecer
* acepta el diálogo para añadir `custom.ts` a tu proyecto

Si ya has añadido este archivo al proyecto, simplemente ve a él en la vista **Explorador**.

## Usar un proyecto compartido en **Extensiones**

Puedes añadir un proyecto compartido como paquete dependiente y reutilizar todos sus bloques. Para ello, haz clic en **Extensiones**, pega el enlace del proyecto compartido y busca.

## Ciclo de desarrollo

Cuando `custom.ts` esté en tu proyecto, puedes cambiar entre este archivo y la vista de bloques. Los bloques se actualizan automáticamente cada vez que cambias.

Si no aparece nada en tu categoría, puede que tengas un error de sintaxis en la definición de tu función. Asegúrate de que tu código compila y de que los comentarios están bien escritos.

## Compartir bloques

La forma más sencilla de compartir tus bloques es compartir el proyecto entero con el [botón compartir](/share).

## Exportar a GitHub

Si quieres seguir usando estos bloques, deberías convertirlos en un [paquete](/extensions).

## custom.ts por defecto

Cuando se crea el archivo `custom.ts`, contiene algo de código de bloques de ejemplo para que puedas empezar. Según tu idioma, el `custom.ts` por defecto se ve así:

```typescript
<br />/**
* Usa este archivo para funciones y bloques personalizados.
* Lee más en https://makecode.calliope.cc/blocks/custom
*/

enum MyEnum {
        //% block="one"
        One,
        //% block="two"
        Two
}

/**
* Bloques personalizados
*/
//% block="Custom" weight=100 color=#0fbc11 icon="<unk> "
namespace custom {
    /**
    * TODO: describe aquí la función
    * @param n describe parameter here. p. ej.: 5
    * @param s describe aquí el parámetro p. ej.: "Hola"
    * @param e describe parameter here
    */
    //% block
    export function foo(n: number, s: String, e: MyEnum): void {
        // Código aquí
    }

    /**
    * TODO: describe aquí tu función
    * @param value describe value p. ej.: 5
    */
    //% block
    export function fib(value: number): number {
    return value <= 1 ? value: fib(value- 1) + fib(value- 2);
    }
}
```