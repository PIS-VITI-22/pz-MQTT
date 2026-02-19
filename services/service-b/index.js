const express = require("express");
const mqtt = require("mqtt");

const APP_PORT = 3002;
const MQTT_URL = process.env.MQTT_URL || "mqtt://mosquitto:1883";


const TOPIC_KAPA = "topic/kapa";

const app = express();
app.use(express.json());

const client = mqtt.connect(MQTT_URL, { clientId: "service-b" });

client.on("connect", () => {
  console.log("✅ service-b connected to MQTT:", MQTT_URL);

  client.subscribe(TOPIC_KAPA, { qos: 1 }, (err, granted) => {
    if (err) console.error("❌ subscribe error:", err);
    else console.log("📡 service-b subscribed:", granted.map(g => `${g.topic}(qos=${g.qos})`).join(", "));
  });
});

client.on("message", (topic, message) => {
  console.log(`📩 service-b got message from ${topic}:`, message.toString());
});

client.on("error", (err) => console.error("⚠️ mqtt error:", err));

app.post("/publish", (req, res) => {
  const payload = req.body?.message ?? "Hello from service-b";
  const qos = Number(req.body?.qos ?? 1);

  client.publish(TOPIC_KAPA, String(payload), { qos }, (err) => {
    if (err) return res.status(500).json({ ok: false, error: err.message });
    res.json({ ok: true, publishedTo: TOPIC_KAPA, qos, payload });
  });
});

app.get("/health", (_, res) => res.json({ ok: true, service: "B" }));

app.listen(APP_PORT, () => console.log(`🚀 service-b HTTP on :${APP_PORT}`));
