# broker/mosquitto.conf
listener 1883 0.0.0.0
allow_anonymous true
persistence true
persistence_location /mosquitto/data/
log_dest stdout
log_type all

---

# broker/docker-compose.yml
services:
  mqtt-broker:
    image: eclipse-mosquitto:latest
    container_name: mosquitto-service
    restart: always
    ports:
      - "1883:1883"
      - "9001:9001"
    volumes:
      - ./mosquitto.conf:/mosquitto/config/mosquitto.conf
      - mosquitto-data:/mosquitto/data
      - mosquitto-log:/mosquitto/log

volumes:
  mosquitto-data:
  mosquitto-log:

---

# .gitignore
broker/data/
broker/log/
*.log
.DS_Store

---

# .editorconfig
root = true

[*]
indent_style = space
indent_size = 2
charset = utf-8
trim_trailing_whitespace = true
insert_final_newline = true

---

# README.md
# STT-PZ-3

## Setup
1. `cd broker`
2. `docker-compose up -d`

## Testing
- Broker: `localhost:1883`
- Client: Postman / MQTT Explorer
- Topic: `stt/pz3/#`
