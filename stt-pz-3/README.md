\# MQTT Lab



1\. Мета роботи

Розгорнути MQTT-брокер, налаштувати конфігурацію та перевірити publish/subscribe механізм.



2\. Використані технології

Eclipse Mosquitto

MQTT

MQTT Explorer (клієнт)



3\. Структура проєкту

stt-pz-3/

&#x20;├── broker/

&#x20;│    └── mosquitto.conf

&#x20;├── screenshots/

&#x20;├── README.md

&#x20;├── .gitignore

&#x20;├── .editorconfig



4\. Конфігурація брокера

listener 1884 0.0.0.0

allow\_anonymous true



5\. Команди запуску

Запуск брокера C:\\Users\\HewlettPackard>"C:\\Program Files (x86)\\Mosquitto\\mosquitto.exe" -c "C:\\Users\\HewlettPackard\\Desktop\\stt-pz-3\\broker\\mosquitto.conf" -v

Subscribe C:\\Users\\HewlettPackard>"C:\\Program Files (x86)\\Mosquitto\\mosquitto\_sub.exe" -h localhost -p 1884 -t test/topic

Publish C:\\Users\\HewlettPackard>"C:\\Program Files (x86)\\Mosquitto\\mosquitto\_pub.exe" -h localhost -p 1884 -t test/topic -m "Hello MQTT"



6\. Основні поняття MQTT

Topic — канал передачі повідомлень (наприклад test/topic)

Publish — відправка повідомлення в topic

Subscribe — підписка на topic для отримання повідомлень

QoS (Quality of Service):

QoS 0 — максимум 1 доставка (можлива втрата)

QoS 1 — гарантована доставка мінімум 1 раз

QoS 2 — рівно 1 раз без дублювання



7\. Тестування

Використано MQTT Explorer:

Host: localhost

Port: 1884

Topic: test/topic

Результат: повідомлення успішно передано між publisher та subscriber.



8\. Висновок

MQTT-брокер розгорнуто успішно, конфігурацію налаштовано, механізм publish/subscribe перевірено через CLI та MQTT Explorer.



9\. Скріншоти

Додано в папку screenshots/:

запуск брокера

підключення MQTT Explorer

publish

отримання повідомлення

