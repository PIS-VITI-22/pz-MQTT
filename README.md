# Practical lesson: pz-MQTT

## Опис
Розгортання MQTT-брокера Mosquitto через Docker.

## Запуск
```bash
cd broker && docker compose up -d
```

## Основні поняття MQTT
- Topic — канал повідомлень
- Publish — публікація повідомлення
- Subscribe — підписка на топік
- QoS — рівень якості доставки (0, 1, 2)

## Тестування
```bash
mosquitto_sub -h localhost -p 1883 -t test/topic
mosquitto_pub -h localhost -p 1883 -t test/topic -m 'Hello MQTT!'
```

## Примітка
Docker недоступний через macOS 12. Конфігурації готові до розгортання.
