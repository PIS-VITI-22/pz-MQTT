# Практична робота — MQTT брокер

**Мета:** розгорнути та налаштувати MQTT-брокер Eclipse Mosquitto у Docker-контейнері, дослідити механізм обміну повідомленнями Publish/Subscribe та перевірити роботу різних рівнів QoS.

---

## Зміст

1. [Теорія](#теорія)
2. [Стек технологій](#стек-технологій)
3. [Структура репозиторію](#структура-репозиторію)
4. [Розгортання](#розгортання)
5. [Конфігурація](#конфігурація)
6. [Тестування](#тестування)
7. [Висновок](#висновок)

---

## Теорія

**MQTT** (Message Queuing Telemetry Transport) — легковаговий протокол передачі повідомлень, побудований на принципі «видавець / передплатник» (Publish / Subscribe). Широко застосовується в IoT, системах моніторингу та event-driven архітектурах.

### Ключові поняття

**Topic** — адреса повідомлення, рядок виду `рівень1/рівень2/рівень3`.  
Wildcards: `+` замінює один рівень, `#` — будь-яку кількість рівнів.

```
sensors/+/temperature   → sensors/room1/temperature, sensors/room2/temperature
home/#                  → home/light, home/door/status, home/kitchen/temp ...
```

**Publish** — клієнт-видавець надсилає повідомлення до брокера в конкретний топік.

**Subscribe** — клієнт-передплатник реєструється на топік і отримує всі повідомлення, що до нього надходять.

**QoS (Quality of Service)** — рівень гарантії доставки:

| Рівень | Назва | Поведінка |
|--------|-------|-----------|
| 0 | At most once | Надсилається один раз, без підтвердження. Повідомлення може бути втрачено |
| 1 | At least once | Брокер підтверджує отримання. Дублювання можливе |
| 2 | Exactly once | Чотиристоронній handshake, повідомлення доставляється рівно один раз |

---

## Стек технологій

| Компонент | Версія / деталі |
|-----------|----------------|
| Docker | ≥ 24.x |
| Docker Compose | plugin v2 |
| Eclipse Mosquitto | 2.0 (офіційний образ) |
| Протокол | MQTT 3.1.1 / 5.0 |
| Інтерфейс тесту | mosquitto_pub / mosquitto_sub (всередині контейнера) |

---

## Структура репозиторію

```
stt-pz-3/
├── broker/
│   ├── config/
│   │   └── mosquitto.conf       ← конфігурація брокера
│   ├── log/                     ← логи (генерується)
│   └── docker-compose.yml       ← опис сервісу
├── screenshots/                 ← докази тестування
├── .editorconfig
├── .gitignore
└── README.md
```

---

## Розгортання

### Перехід до директорії брокера

```bash
cd broker
```

### Запуск контейнера у фоновому режимі

```bash
docker compose up -d
```

### Перевірка стану

```bash
docker compose ps
```

Очікуваний результат:

```
NAME          IMAGE                   STATUS         PORTS
mqtt-broker   eclipse-mosquitto:2.0   Up X seconds   0.0.0.0:1883->1883/tcp, 0.0.0.0:9001->9001/tcp
```

### Перегляд логів у реальному часі

```bash
docker compose logs -f
```

---

## Конфігурація

### `broker/config/mosquitto.conf`

```conf
# Стандартний MQTT-порт (TCP)
listener 1883
protocol mqtt

# WebSocket-порт (для браузерних клієнтів та Postman)
listener 9001
protocol websockets

# Дозвіл анонімних підключень (для лабораторного середовища)
allow_anonymous true

# Персистентність — зберігати стан між перезапусками
persistence true
persistence_location /mosquitto/data/

# Логування
log_dest stdout
log_dest file /mosquitto/log/mosquitto.log
log_type all
```

### `broker/docker-compose.yml`

```yaml
services:
  mosquitto:
    image: eclipse-mosquitto:2.0
    container_name: mqtt-broker
    restart: unless-stopped
    ports:
      - "1883:1883"
      - "9001:9001"
    volumes:
      - ./config/mosquitto.conf:/mosquitto/config/mosquitto.conf:ro
      - ./data:/mosquitto/data
      - ./log:/mosquitto/log
    networks:
      - mqtt-net

networks:
  mqtt-net:
    driver: bridge
```

---

## Тестування

Усі тести виконуються через вбудовані утиліти `mosquitto_pub` та `mosquitto_sub` всередині контейнера.

---

### 1. Базовий Publish / Subscribe

**Термінал 1 — підписка:**

```bash
docker exec -it mqtt-broker mosquitto_sub -h localhost -t test/lab -v
```

**Термінал 2 — публікація:**

```bash
docker exec -it mqtt-broker mosquitto_pub -h localhost -t test/lab -m "Hello MQTT from lab"
```

> Скріншот: `screenshots/pub-sub-basic.png`

---

### 2. Тестування QoS рівнів

**Підписка з QoS 1:**

```bash
docker exec -it mqtt-broker mosquitto_sub -h localhost -t test/qos -q 1 -v
```

**Публікація з різними рівнями QoS:**

```bash
# QoS 0 — без підтвердження
docker exec -it mqtt-broker mosquitto_pub -h localhost -t test/qos -m "message-qos0" -q 0

# QoS 1 — з підтвердженням
docker exec -it mqtt-broker mosquitto_pub -h localhost -t test/qos -m "message-qos1" -q 1

# QoS 2 — рівно один раз
docker exec -it mqtt-broker mosquitto_pub -h localhost -t test/qos -m "message-qos2" -q 2
```

> Скріншот: `screenshots/qos-test.png`

---

### 3. Wildcard-топіки

**Підписка на всі підтопіки `sensors/`:**

```bash
docker exec -it mqtt-broker mosquitto_sub -h localhost -t "sensors/#" -v
```

**Публікація в різні топіки:**

```bash
docker exec -it mqtt-broker mosquitto_pub -h localhost -t sensors/room1/temperature -m 21.3
docker exec -it mqtt-broker mosquitto_pub -h localhost -t sensors/room2/humidity -m 55
docker exec -it mqtt-broker mosquitto_pub -h localhost -t sensors/hall/motion -m detected
```

**Результат:**

```
sensors/room1/temperature 21.3
sensors/room2/humidity 55
sensors/hall/motion detected
```

> Скріншот: `screenshots/sensors-test.png`

---

### Зупинка брокера

```bash
docker compose down
```

---

## Висновок

У ході виконання практичної роботи:

- розгорнуто MQTT-брокер Eclipse Mosquitto у Docker-контейнері
- налаштовано слухачів на портах `1883` (TCP) та `9001` (WebSockets)
- перевірено механізм **Publish / Subscribe** на топіку `test/lab`
- протестовано всі три рівні **QoS** (0, 1, 2)
- досліджено роботу **wildcard-топіків** (`#`, `+`)

Практична робота підтвердила коректність розгортання та налаштування брокера. Протокол MQTT продемонстрував гнучкість у маршрутизації повідомлень та простоту інтеграції через Docker.

---
