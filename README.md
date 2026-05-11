Practical lesson pz-MQTT
Розгортання та налаштування MQTT-брокера
> Створено локальне розгортання MQTT-брокера Eclipse Mosquitto у Docker з прикладами публікації та підписки.
---
Що зроблено
Розгорнуто MQTT-брокер Eclipse Mosquitto у Docker
Налаштовано базову конфігурацію через `broker/mosquitto.conf`
Продемонстровано публікацію та підписку на топік
Описано команди та спосіб перевірки у README.md
---
Структура проєкту
```
├── broker
│   ├── mosquitto.conf       # конфігурація MQTT
│   ├── data                 # збереження стану брокера
│   ├── log                  # логи брокера
├── screenshots              # (опціонально) лог або підтвердження роботи
├── docker-compose.yml      # розгортання брокера
├── README.md
```
---
Розгортання
Встановіть Docker.
Перейдіть до каталогу `pz-MQTT-main`.
Запустіть:
```bash
docker compose up -d
```
Перевірте, що брокер запустився:
```bash
docker compose ps
```
Подивіться лог для підтвердження роботи:
```bash
docker compose logs -f broker
```
---
Конфігурація
Файл `broker/mosquitto.conf` містить базові налаштування:
`persistence true` — зберігання стану
`listener 1883` — MQTT TCP порт
`listener 9001` — порт WebSockets
`allow_anonymous true` — без авторизації для локального тесту
---
Приклад Publish/Subscribe
Підписка на топік
```bash
docker exec -it mqtt-broker mosquitto_sub -h localhost -t "library/events" -v
```
Публікація повідомлення
```bash
docker exec -it mqtt-broker mosquitto_pub -h localhost -t "library/events" -m "Новий запис про книгу"
```
Очікуваний результат
У терміналі підписки має з’явитись:
```
library/events Новий запис про книгу
```
---
Основні поняття MQTT
`Topic` — ієрархічна адреса для обміну повідомленнями
`Publish` — відправка повідомлення на топік
`Subscribe` — підписка на отримання повідомлень з топіка
`QoS` — рівень доставки повідомлень
---
Завершення
Зупинити брокер:
```bash
docker compose down
```
За потреби можна підключитися до брокера з будь-якого MQTT-клієнта, наприклад Postman, MQTT Explorer або MQTT.fx, використовуючи `localhost:1883`.
---
Корисні посилання
MQTT Essentials
Eclipse Mosquitto
MQTT with Postman
