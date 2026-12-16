# device Serial Number

Obtiene el número de serie del @boardname@.

```sig
control.deviceSerialNumber()
```

El software del sistema de tu placa crea un número único para identificar la placa. Puedes usar este número en tu programa si quieres saber en qué placa se está ejecutando.

## Devuelve

* un [número](/types/number) que se crea para identificar de forma única esta placa.

## Ejemplo #example

Escribe el número de serie de la placa en el puerto serie.

```blocks
serial.writeValue("serialnumber", control.deviceSerialNumber());
```

## Véase también #seealso

[número de serie largo del dispositivo](/reference/control/device-long-serial-number),
[versión DAL del dispositivo](/reference/control/device-dal-version)
