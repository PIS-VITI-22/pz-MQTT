from flask import Flask
import paho.mqtt.client as mqtt
from collections import deque
import os
from flask import render_template_string

app = Flask(__name__)
MQTT_BROKER = os.getenv('MQTT_BROKER', 'web3')
NODE_NAME = os.getenv('NODE_NAME', 'subscriber')

messages = deque(maxlen=20)
client = mqtt.Client()

def on_message(client, userdata, msg):
    messages.append(f"{msg.payload.decode()} ({msg.topic})")

client.on_message = on_message
client.connect(MQTT_BROKER, 1883, 60)
client.subscribe("chat/#")
client.loop_start()

html = '''
<h1>📥 Subscriber ({{ node }})</h1>
<h3>Останні повідомлення:</h3>
<ul>{% for msg in messages %}<li>{{ msg }}</li>{% endfor %}</ul>
<script>setTimeout(() => location.reload(), 2000);</script>
'''

@app.route('/')
def index():
    return render_template_string(html, node=NODE_NAME, messages=messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
