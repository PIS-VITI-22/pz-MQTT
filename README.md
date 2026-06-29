# stt-pz-3 — MQTT Broker Deployment

Eclipse Mosquitto 2.x · WebSocket · Docker Compose

---

## MQTT — ключові концепції

### Topic (Тема)
Рядок-адреса повідомлення, розділений `/`. Приклади:
```
sensor/temperature/room1
alerts/fire
service/webapi/status
```
Wildcards:
- `+` — один рівень: `sensor/+/data` відповідає `sensor/temp/data`, `sensor/hum/data`
- `#` — всі рівні: `sensor/#` відповідає `sensor/temp/data`, `sensor/hum/room2/raw`

### Publish / Subscribe
```
Publisher → Broker → Subscriber(s)
  (producer)          (consumer)
```
- Будь-який клієнт може одночасно бути і Publisher, і Subscriber
- Broker маршрутизує повідомлення за темою
- Publisher не знає, хто підписаний

### QoS (Quality of Service)

| Рівень | Назва | Гарантія | Використання |
|--------|-------|----------|--------------|
| QoS 0 | At most once | Без підтвердження. Може бути втрачено | Телеметрія, де пропуск допустимий |
| QoS 1 | At least once | Підтверджено PUBACK. Можлива дублікація | Більшість сценаріїв |
| QoS 2 | Exactly once | 4-крокове рукостискання. Без дублікатів | Фінансові транзакції, критичні події |

### Retain
Повідомлення з `retain=true` зберігається в брокері. Новий підписник отримує його одразу при підписці (без очікування наступної публікації).

### Persistent Session (`Clean Session = false`)
Брокер зберігає підписки та пропущені QoS 1/2 повідомлення для клієнта між підключеннями.

---

## Структура

```
stt-pz-3/
├── broker/
│   ├── mosquitto.conf      # конфігурація Mosquitto
│   ├── docker-compose.yml  # запуск брокера
│   └── client.html         # веб-клієнт MQTT (браузер)
├── screenshots/            # скриншоти тестування
├── .editorconfig
├── .gitignore
└── README.md
```

---

## Запуск

### 1. Запустити брокер

```bash
cd broker
docker compose up -d
```

Перевірка стану:
```bash
docker compose ps
docker compose logs mosquitto
```

### 2. Відкрити веб-клієнт

Відкрити `broker/client.html` у браузері — підключення відбувається через WebSocket до `ws://localhost:9001`.

Або відкрити напряму:
```
start broker/client.html
```

### 3. Зупинити брокер

```bash
docker compose down
```

---

## Тестування через Postman

Postman підтримує MQTT (вкладка **New → MQTT**).

### Підключення
- **URL**: `mqtt://localhost:1883`
- **Client ID**: `postman-test`
- **Clean session**: true

### Subscribe
1. New → MQTT → вставити URL
2. **Topic**: `test/#` → QoS 1 → **Subscribe**

### Publish
1. **Topic**: `test/messages`
2. **Message**: `{"value": 42, "source": "postman"}`
3. QoS: 1 → **Publish**

---

## Тестування через CLI

Потрібен пакет `mosquitto-clients` (або встановлений Mosquitto).

### Підписка (термінал 1)
```bash
# Підписатись на всі теми
mosquitto_sub -h localhost -p 1883 -t "#" -v

# Підписатись з QoS 2
mosquitto_sub -h localhost -p 1883 -t "sensor/#" -q 2 -v
```

### Публікація (термінал 2)
```bash
# Проста публікація
mosquitto_pub -h localhost -p 1883 -t "test/hello" -m "Hello MQTT"

# QoS 1 + retain
mosquitto_pub -h localhost -p 1883 -t "sensor/temp" -m '{"value":22.5}' -q 1 -r

# Перевірка persist-retain
mosquitto_sub -h localhost -p 1883 -t "sensor/temp" -C 1
```

### Через Docker (без локального клієнта)
```bash
# Sub
docker exec mqtt-mosquitto mosquitto_sub -h localhost -t "test/#" -v

# Pub
docker exec mqtt-mosquitto mosquitto_pub -h localhost -t "test/hello" -m "from docker"
```

---

## URL-адреси брокерів

| Протокол | URL | Призначення |
|----------|-----|-------------|
| MQTT TCP | `mqtt://localhost:1883` | CLI-клієнти, бекенд |
| MQTT WebSocket | `ws://localhost:9001` | Браузер, Postman WS |

---

## Порівняння брокерів

| Брокер | TCP | WebSocket | Dashboard | Особливості |
|--------|-----|-----------|-----------|-------------|
| **Eclipse Mosquitto** | 1883 | 9001 | ні | Легкий (~1 MB RAM), FOSS, стандарт IoT |
| **EMQX** | 1883 | `ws://localhost:8083/mqtt` | `http://localhost:18083` (admin/public) | Кластеризація, rule engine, 10M+ підключень |
| **HiveMQ** | 1883 | `ws://localhost:8000/mqtt` | `http://localhost:8080` | Java, enterprise, extensions marketplace |

Для перемикання між брокерами — розкоментувати відповідний сервіс у `docker-compose.yml`.

---

## Mosquitto — конфігурація

Файл `broker/mosquitto.conf`:

| Параметр | Значення | Опис |
|----------|----------|------|
| `listener 1883` | MQTT TCP | Стандартний порт |
| `listener 9001` | WebSocket | Для браузерів |
| `allow_anonymous true` | true | Без автентифікації (dev-режим) |
| `persistence true` | true | Зберігати стан між рестартами |
| `message_size_limit` | 1048576 | Макс. розмір пейлоаду: 1 MB |
| `max_inflight_messages` | 20 | Паралельних QoS 1/2 повідомлень |
| `keepalive_interval` | 60 | Таймаут keep-alive (сек) |

---

## Веб-клієнт (`client.html`)

Вбудований браузерний MQTT-клієнт на базі [mqtt.js](https://github.com/mqttjs/MQTT.js).

**Можливості:**
- Підключення до будь-якого WebSocket-брокера
- Subscribe / Unsubscribe з вибором QoS
- Publish з QoS і retain
- Quick-publish кнопки для типових тем
- Live лог повідомлень з кольоровим кодуванням
- Лічильник отриманих повідомлень
- Wildcard-теми (`#`, `+`)
