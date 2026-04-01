import json
import time
import threading
from flask import Flask, request, redirect
import paho.mqtt.client as mqtt

app = Flask(__name__)

BROKER = "mosquitto"
PORT = 1883

SEND_TOPIC = "chat/web2-to-web1"
RECEIVE_TOPIC = "chat/web1-to-web2"

received_messages = []
sent_messages = []

def current_time():
    return time.strftime("%Y-%m-%d %H:%M:%S")

def on_connect(client, userdata, flags, rc):
    print(f"[web-2] Connected with result code {rc}")
    client.subscribe(RECEIVE_TOPIC)
    print(f"[web-2] Subscribed to {RECEIVE_TOPIC}")

def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"[web-2] Received: {payload}")

    try:
        data = json.loads(payload)
        received_messages.append(data)
        if len(received_messages) > 50:
            received_messages.pop(0)
    except:
        pass

def mqtt_listener():
    client = mqtt.Client(client_id="web-2-listener")
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(BROKER, PORT, 60)
    client.loop_forever()

def publish_message(text):
    client = mqtt.Client(client_id="web-2-publisher")
    client.connect(BROKER, PORT, 60)

    message = {
        "from": "web-2",
        "to": "web-1",
        "text": text,
        "time": current_time()
    }

    payload = json.dumps(message)
    client.publish(SEND_TOPIC, payload)
    client.disconnect()

    sent_messages.append(message)
    if len(sent_messages) > 50:
        sent_messages.pop(0)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form.get("message", "").strip()
        if text:
            publish_message(text)
        return redirect("/")

    html = """
    <html>
    <head>
        <title>Web 2</title>

        <style>
            body { font-family: Arial; margin: 30px; background: #f4f4f4; }
            .box { background: white; padding: 20px; margin-bottom: 20px; border-left: 5px solid #28a745; }
            textarea { width: 100%; height: 80px; }
            button { padding: 10px 20px; margin-top: 10px; }
            .msg { background: #fff; padding: 10px; margin-bottom: 10px; border: 1px solid #ddd; }
        </style>
    </head>
    <body>
        <h1>Web 2</h1>
        <div class="box">
            <h2>Send message to Web 1</h2>
            <form method="post">
                <textarea name="message" placeholder="Enter message for Web 1"></textarea><br>
                <button type="submit">Send</button>
            </form>
        </div>

        <div class="box">
            <h2>Sent messages</h2>
    """
    for msg in reversed(sent_messages):
       html += f"<div class='msg'><b>To:</b> {msg.get('to', '')}<br><b>Time:</b> {msg.get('time', '')}<br><b>Text:</b> {msg.get('text', '')}</div>"

    html += """
        </div>

        <div class="box">
            <h2>Received messages from Web 1</h2>
    """
    for msg in reversed(received_messages):
        html += f"<div class='msg'><b>From:</b> {msg.get('from', '')}<br><b>Time:</b> {msg.get('time', '')}<br><b>Text:</b> {msg.get('text', '')}</div>"

    html += """
        </div>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    thread = threading.Thread(target=mqtt_listener, daemon=True)
    thread.start()
    app.run(host="0.0.0.0", port=5002)