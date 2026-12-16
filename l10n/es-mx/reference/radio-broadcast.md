# Difusión por radio

La extensión "Difusión por radio" tiene bloques con los que puedes enviar mensajes a todas las placas @boardname@ cercanas y recibirlos de ellas. Solo se usan dos bloques: uno para enviar un mensaje de difusión y otro para ejecutar código cuando se recibe un mensaje de difusión.

Un mensaje, que es un [número](/types/number), se envía a todas las placas @boardname@ cercanas del mismo [grupo](/reference/radio/set-group) de radio, o se recibe de ellas.

## Bloques de esta extensión

```cards
radio.sendMessage(0)
radio.onReceivedMessage(0, function() {})
```

## Véase también

[enviar mensaje](/reference/radio/send-message),
[al recibir mensaje](/reference/radio/on-received-message)

```package
radio-broadcast
```
