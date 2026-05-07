# PZ-MQTT - Розгортання та налаштування MQTT-брокера

## Мета
Розгорнути MQTT-брокер за допомогою Docker, налаштувати базову конфігурацію та продемонструвати обмін повідомленнями (Publish/Subscribe).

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
