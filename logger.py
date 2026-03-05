import os, threading
from flask import Flask, jsonify
import paho.mqtt.client as mqtt

app = Flask(__name__)
history = []

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        history.append({"topic": msg.topic, "msg": payload})
    except: pass

def start_mqtt():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "Postman_Logger")
    client.on_message = on_message
    client.connect("web3", 1883, 60)
    client.subscribe("nodes/#")
    client.loop_forever()

@app.route('/')
def index():
    return "<html><body style='background:#121212; color:#00e676; font-family:mono; padding:20px;'><h1>HISTORY</h1><div id='l'></div><script>setInterval(()=>{fetch('/history').then(r=>r.json()).then(data=>{document.getElementById('l').innerHTML = data.reverse().map(i=>'<div>['+i.topic+'] '+i.msg+'</div>').join('')})},1000)</script></body></html>"

@app.route('/history')
def get_history():
    return jsonify(history)

if __name__ == '__main__':
    threading.Thread(target=start_mqtt, daemon=True).start()
    app.run(host='0.0.0.0', port=5000)
