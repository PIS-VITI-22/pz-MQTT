# Практичне заняття «pz-MQTT»: розгортання та налаштування MQTT-брокера

## Виконав

Бахлов Єген

## Реалізація

У Docker Compose розгортаються:

- **Eclipse Mosquitto** — MQTT-брокер;
- **Sender** — окремий Nginx-сервіс із MQTT.js для публікації повідомлень;
- **Subscribe** — окремий Nginx-сервіс із MQTT.js для отримання повідомлень.

Брокер приймає звичайні MQTT-з'єднання на порту `1883` та MQTT over WebSocket на порту `9001`. Для навчального локального середовища дозволені анонімні підключення. Sender доступний на порту `8081`, Subscribe — на `8082`.

## Основні поняття MQTT

- **Topic** — іменований канал обміну повідомленнями, наприклад `bahlov/test/channel`.
- **Publish** — надсилання повідомлення у вибраний topic.
- **Subscribe** — підписка клієнта на topic для отримання повідомлень.
- **QoS** — рівень гарантії доставки: `0` — не більше одного разу, `1` — щонайменше один раз, `2` — рівно один раз. У вебклієнтах використано QoS 0.

## Запуск

Потрібні Docker та Docker Compose. У корені проєкту виконайте:

```bash
docker compose up -d
docker compose ps
```

Після запуску відкрийте у двох вкладках:

- sender: <http://localhost:8081/>;
- subscribe: <http://localhost:8082/>.

Subscribe автоматично підписується на `bahlov/test/channel`. Введіть текст на сторінці Sender і натисніть **«Відправити»** — повідомлення з'явиться у Subscribe.

Зупинка сервісів:

```bash
docker compose down
```

## Перевірка через консоль

Окремо запустіть підписника (команда очікуватиме повідомлення):

```bash
docker compose exec mqtt-broker \
  mosquitto_sub -h localhost -t bahlov/test/channel -q 0 -v
```

В іншому терміналі опублікуйте повідомлення:

```bash
docker compose exec mqtt-broker \
  mosquitto_pub -h localhost -t bahlov/test/channel -q 0 -m "Hello MQTT"
```

Очікуваний лог підписника:

```text
bahlov/test/channel Hello MQTT
```

Стан брокера та його журнал можна перевірити командами:

```bash
docker compose ps
docker compose logs mqtt-broker
```

Для Postman створіть **MQTT Request**, підключіться до `mqtt://localhost:1883`, підпишіться на `bahlov/test/channel` і опублікуйте повідомлення у той самий topic із QoS 0.

## Структура проєкту

```text
.
├── broker
│   └── mosquitto.conf
├── sender
│   └── index.html          # сервіс публікації
├── subscribe
│   └── index.html          # сервіс підписки
├── screenshots            # докази ручної перевірки (за наявності)
├── docker-compose.yml
└── README.md
```

> Анонімний доступ доречний лише для локальної навчальної роботи. У production необхідно налаштувати автентифікацію, ACL і TLS.
