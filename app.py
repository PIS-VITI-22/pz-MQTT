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
    <body style="font-family:sans-serif; background:#f0f2f5; display:flex; justify-content:center; padding:20px;">
        <div style="background:white; padding:20px; border-radius:10px; box-shadow:0 5px 15px rgba(0,0,0,0.1); width:300px;">
            <h2>Node: {NODE}</h2>
            <div id="m" style="height:200px; overflow-y:auto; border:1px solid #ddd; margin-bottom:10px; padding:5px;"></div>
            <input id="t" placeholder="Кому (web1/web2)" style="width:100%; margin-bottom:5px;">
            <input id="txt" placeholder="Повідомлення" style="width:100%; margin-bottom:10px;">
            <button onclick="send()" style="width:100%; background:#1877f2; color:white; border:none; padding:10px; cursor:pointer;">Надіслати</button>
        </div>
        <script>
            function send() {{
                const t = document.getElementById('t').value;
                const txt = document.getElementById('txt').value;
                fetch('/publish?t='+t+'&m='+txt);
                document.getElementById('txt').value = '';
            }}
            setInterval(() => {{
                fetch('/get_messages').then(r=>r.json()).then(d=>{{
                    document.getElementById('m').innerHTML = d.map(x=>'<div style="background:#e7f3ff; margin-bottom:5px; padding:5px; border-radius:5px;">'+x+'</div>').join('');
                }});
            }}, 1000);
        </script>
    </body>
    </html>
    """

@app.route('/publish')
def publish():
    t = request.args.get('t')
    m = request.args.get('m')
    client.publish(f"nodes/{t}", f"Від {NODE}: {m}")
    return "OK"

@app.route('/get_messages')
def get_messages():
    return jsonify(msgs)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
