import paho.mqtt.client as mqtt
import time

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("✅ Python успішно підключився до брокера!")
        client.subscribe("test/makar")
    else:
        print(f"❌ Помилка підключення, код: {rc}")

def on_message(client, userdata, message):
    payload = message.payload.decode()
    print(f"🐍 Python отримав: {payload} у топіку {message.topic}")

# Використовуємо CallbackAPIVersion.VERSION2 для нових версій paho-mqtt
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

print("⏳ Очікування запуску мережі брокера...")
connected = False
while not connected:
    try:
        # Підключаємося до імені сервісу, яке ми вказали в docker-compose
        client.connect("mqtt-broker", 1883, 60)
        connected = True
    except Exception as e:
        print(f"🔄 Брокер ще не готовий, чекаю 2 секунди... ({e})")
        time.sleep(2)

client.loop_forever()