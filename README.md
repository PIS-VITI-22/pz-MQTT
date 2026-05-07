# Practical lesson pz-MQTT  
# Розгортання та налаштування MQTT-брокера  

> Мета — навчитися розгортати брокер,та обмін повідомленнями за допомогою публікації/підписки.

Тестуємо стан батареї та живлення (Power Management)

* Topic: devices/001/power
* Message (JSON):
```
  {
    "battery_level": 14,
    "charging": false,
    "voltage": 3.7,
    "warning": "low_battery"
  }
```

## Запуск проєкту
1. Перейдіть до директорії `broker`.
2. Виконайте команду для запуску брокера:

```bash
   docker compose up -d
```

Брокер буде доступний на localhost:1883

Тестування проводилось за допомогою Postman, результати тестування на скріншотах (screenshots)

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
