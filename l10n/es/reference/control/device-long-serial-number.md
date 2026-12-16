# device Long Serial Number

Obtiene el número de serie largo (de 64 bits) del @boardname@.

```sig
control.deviceSerialNumber()
```

El software del sistema de tu placa crea un número único para identificar la placa. Puedes usar este número en tu programa si quieres saber en qué placa se está ejecutando.

## Devuelve

* un [búfer](/types/buffer) que contiene un valor de 64 bits que identifica de forma única esta placa.

## Ejemplo #example

Escribe el número de serie largo de la placa como cadena de texto Base64 en el puerto serie.

```blocks
console.log("serialnumber: " + control.deviceLongSerialNumber().toBase64())
```

## Véase también #seealso

[versión DAL del dispositivo](/reference/control/device-dal-version),
[número de serie del dispositivo](/reference/control/device-serial-number)
