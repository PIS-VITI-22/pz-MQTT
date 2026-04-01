import json
import threading
import paho.mqtt.client as mqtt
from flask import Flask

BROKER = "mosquitto"
PORT = 1883
TOPICS = [("chat/web1-to-web2", 0), ("chat/web2-to-web1", 0)]

app = Flask(__name__)

messages = []

def on_connect(client, userdata, flags, rc):
    print(f"[collector-service] Connected with result code {rc}")
    client.subscribe(TOPICS)
    print("[collector-service] Subscribed to chat/web1-to-web2 and chat/web2-to-web1")

def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"[collector-service] Received from {msg.topic}: {payload}")

    try:
        data = json.loads(payload)
        item = {
            "topic": msg.topic,
            "from": data.get("from", ""),
            "to": data.get("to", ""),
            "text": data.get("text", ""),
            "time": data.get("time", "")
        }
        messages.append(item)
        if len(messages) > 100:
            messages.pop(0)
    except:
        pass

def mqtt_worker():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, client_id="collector-service")
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(BROKER, PORT, 60)
    client.loop_forever()

@app.route("/")
def index():
    html = """
    <html>
    <head>
        <title>Collector</title>
        <meta http-equiv="refresh" content="3">
        <style>
            body { font-family: Arial, sans-serif; margin: 30px; background: #f4f4f4; }
            h1 { color: #333; }
            .msg { background: white; padding: 10px; margin-bottom: 10px; border-left: 5px solid #ff6600; }
        </style>
    </head>
    <body>
        <h1>Collector Service</h1>
        <p>Messages from Web 1 and Web 2</p>
    """
    for msg in reversed(messages):
        html += f"""
        <div class="msg">
            <b>Topic:</b> {msg['topic']}<br>
            <b>From:</b> {msg['from']}<br>
            <b>To:</b> {msg['to']}<br>
            <b>Time:</b> {msg['time']}<br>
            <b>Text:</b> {msg['text']}
        </div>
        """

    html += """
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    thread = threading.Thread(target=mqtt_worker, daemon=True)
    thread.start()
    app.run(host="0.0.0.0", port=5000)