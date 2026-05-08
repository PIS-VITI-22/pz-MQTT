# Розгортання та налаштування MQTT-брокера

> Мета — навчитися розгортати брокер,та обмін повідомленнями за допомогою публікації/підписки в Postman

Тестуємо діагностику та логи (Live Logging)

* Topic: dev/esp32-node-01/logs/debug
* Message (JSON):
```
  {
    "level": "DEBUG",
    "module": "WiFi_Manager",
    "message": "Attempting reconnection to SSID: Home_Network",
    "attempt": 3,
    "free_heap": 124560
}
```

## Запуск проєкту
1. Перейдіть до директорії `broker`.
2. Виконайте команду для запуску брокера:

```bash
   docker compose up -d
```

Брокер буде доступний на localhost:1883

Тестування проводилось за допомогою Postman, результати тестування відобразимо на скріншотах (screenshots)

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
