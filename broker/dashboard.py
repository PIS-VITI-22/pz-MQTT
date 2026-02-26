from flask import Flask
import paho.mqtt.client as mqtt
import os
import time

app = Flask(__name__)
MQTT_BROKER = os.getenv('MQTT_BROKER', 'web3')

count = 0
messages = []

client = mqtt.Client()
def on_message(client, userdata, msg):
    global count
    count += 1
    messages.append(f"{time.strftime('%H:%M:%S')} | {msg.topic} | {msg.payload.decode()}")
    if len(messages) > 10: messages.pop(0)  # останні 10

client.on_message = on_message
client.connect(MQTT_BROKER, 1883, 60)
client.subscribe("#")
client.loop_start()

@app.route('/')
def dashboard():
    html = f'''
    <h1>📊 MQTT Dashboard</h1>
    <h2>Повідомлень: <span style="color:green;font-size:2em">{count}</span></h2>
    
    <h3>Останні:</h3>
    <ul style="background:#333;color:white;padding:20px;">
    '''
    for msg in messages:
        html += f'<li>{msg}</li>'
    html += '''
    </ul>
    <p><a href="http://localhost:8081">Publisher</a> | <a href="http://localhost:8082">Subscriber</a></p>
    <script>setTimeout(()=>location.reload(), 2000);</script>
    '''
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
