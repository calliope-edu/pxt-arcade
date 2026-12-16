# Crear

Crea un nuevo arreglo para guardar uno o varios elementos.

## Crear un arreglo

### Arreglo vacío

Puedes crear arreglos vacíos. Si lo haces, tienes que definir el [tipo](/types) del arreglo. Esto es un arreglo vacío:

```typescript
let leer: string[] = []
```

```blocks
let leer: string[] = []
```

### Arreglo con un elemento

Puedes crear e *inicializar* un arreglo con un elemento. Los arreglos que se crean con al menos un elemento toman automáticamente el [tipo](/types) de ese valor. Esto se llama *inferencia de tipos*.

```block
let unValor = ["Valor"]
```

### Arreglo con varios elementos

Crea arreglos con varios elementos si quieres.

```block
let zweiElemente = [1, 2]
```

## Ejemplos

Crea un arreglo de números vacío. Después añade dos números al arreglo.

```blocks
let spielergebnisse: number[] = []; 
spielergebnisse.push(98); 
spielergebnisse.push(75); 
let letztesSpielergebnis = spielergebnisse.pop();
```

Crea un arreglo con dos palabras y luego intercámbialas dentro del arreglo.

```blocks
let words = ["Hola", "ahí"]
let swap = words[0];
words[0] = words[1];
words[1] = swap;
```