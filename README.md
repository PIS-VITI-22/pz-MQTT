# Practical lesson pz-MQTT  
# Розгортання та налаштування MQTT-брокера  

> Розгортання MQTT-брокера Mosquitto у Docker та перевірка роботи через Postman.

---

## Структура проєкту

```
├── pz-MQTT
│   ├── broker
│   │   ├── mosquitto.conf     # конфігурація брокера
│   │   └── docker-compose.yml
│   ├── screenshots            # скріншоти Publish/Subscribe
│   ├── .editorconfig
│   ├── .gitignore
│   └── README.md
```

---

## Основні поняття MQTT

| Поняття | Опис |
|---|---|
| **Broker** | Сервер, який приймає та розподіляє повідомлення |
| **Topic** | Канал повідомлень, наприклад `home/temperature` |
| **Publish** | Надіслати повідомлення в топік |
| **Subscribe** | Підписатися на топік і отримувати повідомлення |
| **QoS 0** | Доставка без підтвердження (at most once) |
| **QoS 1** | Доставка мінімум один раз (at least once) |
| **QoS 2** | Доставка рівно один раз (exactly once) |

---

## Як запустити

```bash
cd broker
docker compose up -d
```

Брокер запуститься на:
- `mqtt://localhost:1883` — основний MQTT порт
- `ws://localhost:9001` — WebSocket (для Postman)

### Зупинити
```bash
docker compose down
```

---

## Тестування через Postman

### Підключення
1. Відкрити Postman → New → MQTT
2. URL: `mqtt://localhost:1883`
3. Натиснути **Connect**

### Subscribe (підписка)
1. Вкладка **Subscribe**
2. Topic: `test/messages`
3. Натиснути **Subscribe**

### Publish (публікація)
1. Вкладка **Publish**
2. Topic: `test/messages`
3. Message: `Привіт від Postman!`
4. Натиснути **Send**

У вкладці Subscribe з'явиться отримане повідомлення.

---

## Скріншоти

Скріншоти роботи Publish/Subscribe знаходяться в папці `screenshots/`.

---

## Useful links

[MQTT Essentials](https://www.hivemq.com/mqtt-essentials/)

[Eclipse Mosquitto](https://mosquitto.org/)

[MQTT with Postman](https://learning.postman.com/docs/sending-mqtt-messages/intro-to-mqtt/)
