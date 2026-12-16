# device Dal Version

Obtiene la información de versión del software del sistema del @boardname@.

```sig
control.deviceDalVersion()
```

## Devuelve

* una [cadena de texto](/types/string) que representa la versión del software del sistema (DAL) de la placa.

Devuelve `"sim"` si se está ejecutando el simulador y `"linux"` si el programa se ejecuta en una Raspberry Pi.

## Ejemplo #example

Escribe la versión del software del sistema en el puerto serie.

```blocks
serial.writeLine("DAL version = " + control.deviceDalVersion());
```

## Véase también #seealso

[número de serie del dispositivo](/reference/control/device-serial-number)
