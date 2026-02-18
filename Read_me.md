# Practical lesson pz-MQTT
# Розгортання та налаштування MQTT-брокера

## Мета роботи

Навчитися:
- розгортати MQTT-брокер
- працювати з протоколом MQTT
- виконувати Publish/Subscribe
- розуміти основні поняття MQTT

---

## Використаний брокер

Eclipse Mosquitto (Docker)

---

## Запуск брокера

У папці broker виконати:

docker compose up -d

Перевірити що контейнер працює:

docker ps

---

## Перевірка роботи

### Підключення через Postman

Protocol: MQTT  
Host: localhost  
Port: 1883 (або 9001 для WebSocket)

---

## Основні поняття MQTT

### Topic
Логічний канал для передачі повідомлень.

Приклад:
home/temperature

---

### Publish
Надсилання повідомлення в topic.

---

### Subscribe
Підписка на topic для отримання повідомлень.

---

### QoS

QoS 0 — At most once  
QoS 1 — At least once  
QoS 2 — Exactly once  

---

## Демонстрація

1. Створено Subscribe на topic:
   test/topic

2. Виконано Publish:
   Message: Hello MQTT

3. Повідомлення отримано підписником.

(Скріншоти знаходяться у папці screenshots)

---

## Висновок

Було розгорнуто MQTT-брокер через Docker.
Налаштовано базову конфігурацію.
Виконано Publish/Subscribe через MQTT-клієнт.
Протокол MQTT протестовано успішно.
