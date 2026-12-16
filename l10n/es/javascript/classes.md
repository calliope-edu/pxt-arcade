# Clases

El JavaScript tradicional usa funciones y herencia basada en prototipos para construir componentes reutilizables. Esto puede resultar un poco raro a quienes están acostumbrados a un enfoque orientado a objetos, en el que las clases heredan funcionalidad y los objetos se crean a partir de esas clases.

Desde ECMAScript 2015, también llamado ECMAScript 6, quienes programan en JavaScript pueden construir sus aplicaciones con este enfoque orientado a objetos y basado en clases. TypeScript te permite usar estas técnicas.

Veamos un ejemplo sencillo basado en clases:

```typescript
class Greeter {
    greeting: string;
    constructor(message: string) {
        this.greeting = message;
    }
    greet() {
        return "Hello, " + this.greeting;
    }
}

let greeter = new Greeter("world");
```

Declaramos una clase nueva `Greeter`. Esta clase tiene tres miembros: una propiedad llamada `greeting`, un constructor y un método `greet`.

Seguro que te das cuenta de que, dentro de la clase, ponemos `this.` delante cuando nos referimos a un miembro de la clase. Eso indica que accedemos a un miembro.

En la última línea creamos con `new` una instancia de la clase `Greeter`. Así se llama al constructor que definimos antes: se crea un objeto nuevo con la forma de `Greeter` y el constructor lo inicializa.

## Herencia

En TypeScript podemos usar los patrones habituales de la programación orientada a objetos. Uno de los patrones más básicos de la programación basada en clases es, claro, ampliar clases existentes mediante la herencia para crear otras nuevas.

Veamos un ejemplo:

```typescript-ignore
class Animal {
    name: string;
    constructor(theName: string) { this.name = theName; }
    move(distanceInMeters: number = 0) {
        console.log(`${this.name} moved ${distanceInMeters}m.`);
    }
}

class Snake extends Animal {
    constructor(name: string) { super(name); }
    move(distanceInMeters = 5) {
        console.log("Slithering...");
        super.move(distanceInMeters);
    }
}

class Horse extends Animal {
    constructor(name: string) { super(name); }
    move(distanceInMeters = 45) {
        console.log("Galloping...");
        super.move(distanceInMeters);
    }
}

let sam = new Snake("Sammy the Python");
let tom: Animal = new Horse("Tommy the Palomino");

sam.move();
tom.move(34);
```

Este ejemplo muestra algunas funciones de herencia de TypeScript que también son habituales en otros lenguajes. Aquí se usa la palabra clave `extends` para crear una subclase. Lo ves en que `Horse` y `Snake` son subclases de la clase base `Animal` y tienen acceso a sus funciones.

Las clases derivadas que tienen un constructor deben llamar a `super()`, que ejecuta el constructor de la clase base.

El ejemplo también muestra cómo sustituir métodos de la clase base por métodos adaptados a la subclase. Aquí, tanto `Snake` como `Horse` crean un método `move` que sustituye al `move` de `Animal` y le da una funcionalidad propia de cada clase. Fíjate: aunque `tom` está declarado como `Animal`, su valor es un `Horse`, por eso `tom.move(34)` llama al método sustituto de `Horse`:

```Text
Slithering...
Sammy the Python moved 5m.
Galloping...
Tommy the Palomino moved 34m.
```

## Modificadores public, private y protected

### Público (public) por defecto

En nuestros ejemplos hemos podido acceder libremente a los miembros declarados desde cualquier parte del programa. Si conoces las clases de otros lenguajes, quizá te hayas dado cuenta de que no hemos tenido que usar la palabra `public`; en C#, por ejemplo, cada miembro tiene que marcarse expresamente como `public` para ser visible. En TypeScript, cada miembro es `public` por defecto.

Aun así, puedes marcar un miembro expresamente como `public`. La clase `Animal` de la sección anterior también la podríamos haber escrito así:

```typescript-ignore
class Animal {
    public name: string;
    public constructor(theName: string) { this.name = theName; }
    public move(distanceInMeters: number) {
        console.log(`${this.name} moved ${distanceInMeters}m.`);
    }
}
```

### Entender `private`

Cuando un miembro está marcado como `private`, no se puede acceder a él desde fuera de su clase. Por ejemplo:

```typescript-ignore
class Animal {
    private name: string;
    constructor(theName: string) { this.name = theName; }
}

new Animal("Cat").name; // Error: 'name' is private;
```

TypeScript tiene un sistema de tipos estructural. Cuando comparamos dos tipos distintos, vengan de donde vengan, y los tipos de todos sus miembros son compatibles, entonces los propios tipos también se consideran compatibles.

Con los tipos que tienen miembros `private` y `protected` es distinto. Para que dos tipos se consideren compatibles, si uno tiene un miembro `private`, el otro también tiene que tener un miembro `private` que venga de la misma declaración. Lo mismo vale para los miembros `protected`.

Veamos con un ejemplo cómo funciona esto en la práctica:

```typescript-ignore
class Animal {
    private name: string;
    constructor(theName: string) { this.name = theName; }
}

class Rhino extends Animal {
    constructor() { super("Rhino"); }
}

class Employee {
    private name: string;
    constructor(theName: string) { this.name = theName; }
}

let animal = new Animal("Goat");
let rhino = new Rhino();
let employee = new Employee("Bob");

animal = rhino;
animal = employee; // Error: 'Animal' and 'Employee' are not compatible
```

En este ejemplo tenemos un `Animal` y un `Rhino`, donde `Rhino` es una subclase de `Animal`. Además hay una clase nueva `Employee` que, por su forma, es igual que `Animal`. Creamos instancias de estas clases e intentamos asignarlas unas a otras para ver qué pasa. Como `Animal` y `Rhino` comparten la parte `private` de su forma a partir de la misma declaración `private name: string` en `Animal`, son compatibles. Pero con `Employee` no pasa lo mismo. Si asignamos un `Employee` a `Animal`, obtenemos un error que dice que estos tipos no son compatibles. Aunque `Employee` también tiene un miembro `private` llamado `name`, no es el que declaramos en `Animal`.

### Entender `protected`

El modificador `protected` se comporta de forma parecida a `private`, con la diferencia de que a los miembros declarados como `protected` también se puede acceder desde instancias de clases derivadas. Por ejemplo:

```typescript-ignore
class Person {
    protected name: string;
    constructor(name: string) { this.name = name; }
}

class Employee extends Person {
    private department: string;

    constructor(name: string, department: string) {
        super(name);
        this.department = department;
    }

    public getElevatorPitch() {
        return `Hello, my name is ${this.name} and I work in ${this.department}.`;
    }
}

let howard = new Employee("Howard", "Sales");
console.log(howard.getElevatorPitch());
console.log(howard.name); // error
```

Fíjate: no podemos usar `name` desde fuera de `Person`, pero sí dentro de un método de instancia de `Employee`, porque `Employee` deriva de `Person`.
