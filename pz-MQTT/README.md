# MQTT Практична робота

## Мета
- Розгорнути MQTT-брокер
- Ознайомитись з принципом роботи MQTT
- Виконати publish/subscribe

## Використаний брокер
Mosquitto (через Docker)

## Запуск
docker-compose up -d

## Перевірка

Підписка:
mosquitto_sub -h localhost -t test/topic

Публікація:
mosquitto_pub -h localhost -t test/topic -m "Hello MQTT_DUBROV"

## Принцип роботи
MQTT працює за моделлю Publisher/Subscriber:
- Publisher відправляє повідомлення
- Subscriber отримує
- Broker посередник
