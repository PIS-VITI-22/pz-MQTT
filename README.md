# Практичне завдання: Розгортання MQTT-брокера

**Студент:** Купка Дмитро  
**Група:** 2201  
**Тема:** Розгортання MQTT-брокера, налаштування Publish/Subscribe та перевірка працездатності сервісу.

---

## 1. Мета роботи

Мета практичного завдання — розгорнути MQTT-брокер локально у Docker, налаштувати базову конфігурацію сервісу, ознайомитися з основними принципами роботи MQTT-протоколу та виконати перевірку публікації й підписки на MQTT-топіки.

---

## 2. Структура проєкту

```text
stt-pz-3
├── broker
│   ├── mosquitto.conf
│   └── docker-compose.yml
├── screenshots
│   └── .gitkeep
├── .editorconfig
├── .gitignore
└── README.md
```

---

## 3. Основні поняття MQTT

**MQTT** — легкий протокол обміну повідомленнями, який працює за моделлю **Publish/Subscribe**.

**Broker** — сервер, який приймає повідомлення від видавців і передає їх підписникам. У цій роботі використовується **Eclipse Mosquitto**.

**Topic** — тема або канал обміну повідомленнями. Приклад:

```text
test/topic
```

**Publish** — публікація повідомлення у певну тему.

**Subscribe** — підписка клієнта на певну тему для отримання повідомлень.

**QoS** — Quality of Service, рівень гарантії доставки повідомлення:

| QoS | Назва | Опис |
|---|---|---|
| 0 | At most once | Повідомлення доставляється максимум один раз |
| 1 | At least once | Повідомлення доставляється мінімум один раз |
| 2 | Exactly once | Повідомлення доставляється рівно один раз |

---

## 4. Конфігурація брокера

Файл:

```text
broker/mosquitto.conf
```

Основні параметри:

```conf
listener 1883
protocol mqtt
allow_anonymous true
persistence true
persistence_location /mosquitto/data/
log_dest stdout
max_connections 100
```

Пояснення:

| Параметр | Призначення |
|---|---|
| `listener 1883` | стандартний MQTT-порт |
| `protocol mqtt` | використання MQTT-протоколу |
| `allow_anonymous true` | дозволено підключення без логіна і пароля для навчальної роботи |
| `persistence true` | увімкнено збереження стану |
| `log_dest stdout` | логи виводяться у Docker-консоль |

---

## 5. Запуск MQTT-брокера

Перейти в папку брокера:

```bash
cd broker
```

Запустити контейнер:

```bash
docker compose up -d
```

Перевірити роботу контейнера:

```bash
docker ps
```

У списку має бути контейнер:

```text
kupka-mosquitto
```

---

## 6. Перегляд логів

```bash
docker logs kupka-mosquitto
```

У логах має бути видно, що Mosquitto запущено і слухає порт `1883`.

---

## 7. Демонстрація Publish/Subscribe

Потрібно відкрити два термінали.

### Термінал 1 — підписка

```bash
docker exec -it kupka-mosquitto mosquitto_sub -h localhost -t test/topic
```

### Термінал 2 — публікація

```bash
docker exec -it kupka-mosquitto mosquitto_pub -h localhost -t test/topic -m "Hello MQTT from Kupka Dmytro 2201"
```

### Очікуваний результат

У першому терміналі має з’явитися:

```text
Hello MQTT from Kupka Dmytro 2201
```

---

## 8. Перевірка QoS

Підписка з QoS 1:

```bash
docker exec -it kupka-mosquitto mosquitto_sub -h localhost -t unit/food/storage -q 1
```

Публікація з QoS 1:

```bash
docker exec -it kupka-mosquitto mosquitto_pub -h localhost -t unit/food/storage -q 1 -m "Temperature is normal"
```

Очікуваний результат:

```text
Temperature is normal
```

---

## 9. Перевірка через MQTT Explorer

Параметри підключення:

| Поле | Значення |
|---|---|
| Host | `localhost` |
| Port | `1883` |
| Protocol | `mqtt://` |
| Username | не заповнювати |
| Password | не заповнювати |

Після підключення можна підписатися на `test/topic` і опублікувати тестове повідомлення.

---

## 10. Перевірка через Postman

У Postman потрібно створити MQTT-запит із підключенням:

```text
mqtt://localhost:1883
```

Далі:

1. підписатися на topic `test/topic`;
2. опублікувати повідомлення `Hello MQTT from Postman`;
3. перевірити отримання повідомлення.

---

## 11. Докази виконання

Скріншоти потрібно додати у папку:

```text
screenshots
```

Рекомендовані скріншоти:

1. запуск `docker compose up -d`;
2. результат `docker ps`;
3. підписка `mosquitto_sub`;
4. публікація `mosquitto_pub`;
5. отримане повідомлення.

---

## 12. Зупинка сервісу

```bash
docker compose down
```

---

## 13. Команди для GitHub

```bash
git init
git add .
git commit -m "Купка Дмитро 2201 MQTT practical task"
git branch -M main
git remote add origin https://github.com/DmutroKupka/stt-pz-3.git
git push -u origin main
```

---

## 14. Висновок

У ході практичного завдання було розгорнуто MQTT-брокер Eclipse Mosquitto у Docker. Було налаштовано базову конфігурацію, перевірено запуск контейнера, переглянуто логи та виконано демонстрацію механізму Publish/Subscribe. Також розглянуто основні поняття MQTT: topic, publish, subscribe та QoS.
