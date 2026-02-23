import os
import threading
from flask import Flask, jsonify
import paho.mqtt.client as mqtt

app = Flask(__name__)
history = []

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        topic = msg.topic
        history.append({"topic": topic, "msg": payload})
        print(f"Logged: {topic} -> {payload}")
    except Exception as e:
        print(f"Error: {e}")

def start_mqtt():
    # Використовуємо VERSION1 для сумісності з твоїми попередніми налаштуваннями
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "Postman_Web_Logger")
    client.on_message = on_message
    
    # Чекаємо підключення до брокера
    try:
        client.connect("web3", 1883, 60)
        client.subscribe("nodes/#")
        client.loop_forever()
    except Exception as e:
        print(f"MQTT Connection Error: {e}")

@app.route('/')
def index():
    return """
    <html>
    <head>
        <title>Postman - Global Message History</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #121212; color: #e0e0e0; margin: 0; padding: 20px; }
            h1 { color: #00e676; border-bottom: 2px solid #333; padding-bottom: 10px; }
            #logs { display: flex; flex-direction: column; gap: 10px; margin-top: 20px; }
            .entry { background: #1e1e1e; padding: 15px; border-radius: 8px; border-left: 5px solid #00e676; box-shadow: 0 2px 5px rgba(0,0,0,0.3); animation: fadeIn 0.3s ease; }
            .topic { color: #ff9100; font-weight: bold; margin-right: 10px; }
            .msg { color: #81d4fa; }
            @keyframes fadeIn { from { opacity: 0; transform: translateY(-10px); } to { opacity: 1; transform: translateY(0); } }
        </style>
    </head>
    <body>
        <h1>📜 MQTT Global History (Postman)</h1>
        <div id="logs"></div>
        <script>
            function updateLogs() {
                fetch('/history')
                    .then(r => r.json())
                    .then(data => {
                        const container = document.getElementById('logs');
                        container.innerHTML = data.reverse().map(item => 
                            `<div class="entry">
                                <span class="topic">[${item.topic}]</span> 
                                <span class="msg">${item.msg}</span>
                            </div>`
                        ).join('');
                    });
            }
            setInterval(updateLogs, 1000);
            updateLogs();
        </script>
    </body>
    </html>
    """

@app.route('/history')
def get_history():
    return jsonify(history)

if __name__ == '__main__':
    # Запускаємо MQTT клієнт у фоновому потоці, щоб він не блокував Flask
    threading.Thread(target=start_mqtt, daemon=True).start()
    app.run(host='0.0.0.0', port=5000)
