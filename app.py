import os, json
from flask import Flask, request, jsonify
import paho.mqtt.client as mqtt

app = Flask(__name__)
msgs = []
NODE = os.getenv('NODE_NAME', 'unknown')
BROKER = os.getenv('MQTT_BROKER', 'web3')

def on_message(c, u, m):
    msgs.append(m.payload.decode())

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, NODE)
client.on_message = on_message
client.connect(BROKER, 1883)
client.subscribe(f"nodes/{NODE}")
client.loop_start()

@app.route('/')
def index():
    return f"""
    <html>
    <head>
        <title>Node {NODE}</title>
        <style>
            body {{ font-family: 'Segoe UI', sans-serif; background: #f0f2f5; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }}
            .card {{ background: white; padding: 30px; border-radius: 16px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); width: 350px; }}
            h1 {{ color: #1c1e21; font-size: 24px; margin-top: 0; display: flex; justify-content: space-between; }}
            .status {{ font-size: 12px; color: #42b72a; border: 1px solid #42b72a; padding: 2px 8px; border-radius: 10px; }}
            #m {{ height: 250px; overflow-y: auto; border: 1px solid #ddd; border-radius: 8px; padding: 10px; margin-bottom: 15px; background: #fafafa; }}
            .msg-item {{ background: #e7f3ff; padding: 8px 12px; border-radius: 18px; margin-bottom: 8px; font-size: 14px; align-self: flex-start; border-bottom-left-radius: 2px; }}
            input {{ width: 100%; padding: 10px; margin-bottom: 10px; border: 1px solid #ddd; border-radius: 8px; box-sizing: border-box; }}
            button {{ width: 100%; padding: 10px; background: #1877f2; color: white; border: none; border-radius: 8px; font-weight: bold; cursor: pointer; transition: 0.2s; }}
            button:hover {{ background: #166fe5; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1><span>Вузол: {NODE}</span> <span class="status">Online</span></h1>
            <div id="m"></div>
            <input id="t" placeholder="Кому (напр. web1 або web2)">
            <input id="txt" placeholder="Ваше повідомлення...">
            <button onclick="send()">Надіслати</button>
        </div>
        <script>
            function send() {{
                const t = document.getElementById('t').value;
                const txt = document.getElementById('txt').value;
                if(!t || !txt) return;
                fetch('/publish?t='+t+'&m='+txt);
                document.getElementById('txt').value = '';
            }}
            setInterval(() => {{
                fetch('/get_messages').then(r=>r.json()).then(d=>{{
                    const container = document.getElementById('m');
                    container.innerHTML = d.map(x=>'<div class="msg-item">'+x+'</div>').join('');
                    container.scrollTop = container.scrollHeight;
                }});
            }}, 1000);
        </script>
    </body>
    </html>
    """

@app.route('/publish')
def publish():
    t, m = request.args.get('t'), request.args.get('m')
    client.publish(f"nodes/{t}", f"Від {NODE}: {m}")
    return "OK"

@app.route('/get_messages')
def get_messages():
    return jsonify(msgs)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
