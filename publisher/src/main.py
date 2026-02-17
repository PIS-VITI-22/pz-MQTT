import os
import time
import json
import paho.mqtt.client as mqtt

# Імпортуємо наші стратегії
from strategies.temperature import TemperatureSensorStrategy
from strategies.cpu_load import CpuLoadStrategy

# Зчитуємо налаштування з змінних оточення (Docker передасть їх сюди)
BROKER = os.getenv('BROKER_HOST', 'localhost')
PORT = int(os.getenv('BROKER_PORT', 1883))
TOPIC = os.getenv('TOPIC', 'sensors/data')

def connect_mqtt():
    client = mqtt.Client()
    while True:
        try:
            print(f"Connecting to MQTT Broker at {BROKER}:{PORT}...")
            client.connect(BROKER, PORT, 60)
            print("Successfully connected!")
            return client
        except Exception as e:
            print(f"Connection failed: {e}. Retrying in 5 seconds...")
            time.sleep(5)

def main():
    client = connect_mqtt()
    client.loop_start() # Запускаємо мережевий потік

    # Ініціалізація стратегій (Context)
    sensors = [
        TemperatureSensorStrategy(),
        CpuLoadStrategy()
    ]

    try:
        while True:
            for sensor in sensors:
                # ПОЛІМОРФІЗМ: викликаємо .read_value() для різних об'єктів
                data = sensor.read_value()
                payload = json.dumps(data)

                client.publish(TOPIC, payload)
                print(f"[Published] {payload}")

            time.sleep(5)
    except KeyboardInterrupt:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()