from flask import Flask, request, render_template_string
import paho.mqtt.client as mqtt
import os

app = Flask(__name__)
MQTT_BROKER = os.getenv('MQTT_BROKER', 'web3')
NODE_NAME = os.getenv('NODE_NAME', 'publisher')

client = mqtt.Client()
client.connect(MQTT_BROKER, 1883, 60)

html = '''
<h1>📤 Publisher ({{ node }})</h1>
<form method="POST">
    <input name="message" placeholder="Введи повідомлення" required>
    <button type="submit">Надіслати → MQTT</button>
</form>
{% if messages %}
<h3>Надіслані:</h3><ul>{% for m in messages[-5:] %}<li>{{ m }}</li>{% endfor %}</ul>
{% endif %}
'''

messages_sent = []
@app.route('/', methods=['GET', 'POST'])
def index():
    global messages_sent
    if request.method == 'POST':
        msg = request.form['message']
        client.publish("chat/messages", f"{NODE_NAME}: {msg}")
        messages_sent.append(f"{NODE_NAME}: {msg}")
        return render_template_string(html, node=NODE_NAME, messages=messages_sent)
    return render_template_string(html, node=NODE_NAME, messages=messages_sent)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
