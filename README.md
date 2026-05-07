# Практичне заняття: PZ-MQTT
## Розгортання та налаштування MQTT-брокера

Конфігурація для розгортання брокера **Eclipse Mosquitto** за допомогою Docker.

Тестування MQTT-брокера через Postman.

## Події безпеки (Security/Alerts)

Тестування термінових повідомлень з високим пріоритетом.

* **Topic:** - home/security/alerts
* **Message (JSON):**
```
  {
  "event": "motion_detected",
  "zone": "backyard",
  "camera_id": "cam_04",
  "timestamp": "2026-05-06T16:20:00Z"
  }

```

---

## Структура проєкту

- `broker/mosquitto.conf` — конфігураційний файл брокера.
- `broker/docker-compose.yml` — опис сервісу для Docker.
- `screenshots/` — докази успішного тестування (Publish/Subscribe).

---

## Основні поняття MQTT

У ході роботи було опрацьовано такі терміни:
* **Topic (Топік):** Шлях, за яким класифікуються повідомлення.
* **Publish (Публікація):** Відправка повідомлення в певний топік.
* **Subscribe (Підписка):** Реєстрація клієнта на отримання повідомлень з певного топіка.
* **QoS (Quality of Service):** Рівень гарантії доставки:
  * `0`: Максимум один раз (швидко, без підтвердження).
  * `1`: Мінімум один раз (потребує підтвердження PUBACK).
  * `2`: Рівно один раз (найскладніший механізм, 4 кроки).

---

## Як запустити

1. Перейдіть до директорії з брокером:
   ```bash
   cd pz-MQTT/broker
2. Запустіть контейнер:
   ```bash
   docker compose up -d
3. Перевірте статус:
   ```bash
   docker ps

Брокер буде доступний за адресою localhost:1883.

```
├── pz-MQTT
│   ├── broker
│   │   ├── <mqtt>.conf     # конфігурація MQTT
│   │   ├── docker-compose.yml # варіант розгортання брокера
│   ├── screenshots            # докази роботи Publish/Subscribe або Gateway routes
│   ├── .editorconfig
│   ├── .gitignore
│   ├── README.md
└──

```