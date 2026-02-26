import paho.mqtt.client as mqtt
from flask import Flask
import os
import time

app = Flask(__name__)

MQTT_BROKER = os.getenv('MQTT_BROKER', 'localhost')
MQTT_PORT = int(os.getenv('MQTT_PORT', 1883))
NODE_NAME = os.getenv('NODE_NAME', 'unknown')

print(f"🚀 {NODE_NAME} starting. Broker: {MQTT_BROKER}:{MQTT_PORT}")

def on_connect(client, userdata, flags, rc):
    print(f"✅ {NODE_NAME} connected to MQTT")
    client.subscribe("test/#")

def on_message(client, userdata, msg):
    print(f"📨 {NODE_NAME} <- {msg.topic}: {msg.payload.decode()}")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(MQTT_BROKER, MQTT_PORT, 60)
client.loop_start()

@app.route('/')
def home():
    return f"<h1>{NODE_NAME} MQTT Client</h1><p>Broker: {MQTT_BROKER}:{MQTT_PORT}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
