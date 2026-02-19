# PZ-MQTT Project

A microservices project using MQTT (Message Queuing Telemetry Transport) for communication between services via an Eclipse Mosquitto broker.

## Project Structure

```
pz-MQTT/
├── broker/
│   ├── mosquitto.conf       # Mosquitto broker configuration
│   └── docker-compose.yml   # Docker Compose setup for broker
├── services/
│   ├── service-a/           # Consumer service
│   │   ├── Dockerfile
│   │   ├── package.json
│   │   └── index.js
│   └── service-b/           # Producer service
│       ├── Dockerfile
│       ├── package.json
│       └── index.js
├── screenshots/             # Project screenshots
├── .editorconfig           # Editor configuration
├── .gitignore              # Git ignore patterns
└── README.md               # This file
```

## Getting Started

### Prerequisites
- Docker & Docker Compose
- Node.js 16+ (for local development)

### Running with Docker Compose

1. **Start the MQTT broker:**
```bash
cd broker
docker-compose up -d
```

2. **Start the services:**

For Service A:
```bash
cd services/service-a
docker build -t service-a .
docker run --network broker_pz-network -e MQTT_BROKER=mqtt://mosquitto:1883 service-a
```

For Service B:
```bash
cd services/service-b
docker build -t service-b .
docker run --network broker_pz-network -e MQTT_BROKER=mqtt://mosquitto:1883 service-b
```

### Running Locally (without Docker)

1. Start the Mosquitto broker (install locally or use Docker):
```bash
docker run -p 1883:1883 -p 9001:9001 eclipse-mosquitto
```

2. In separate terminals:

Service A:
```bash
cd services/service-a
npm install
npm start
```

Service B:
```bash
cd services/service-b
npm install
npm start
```

## Services

### Service A (Consumer)
- Connects to MQTT broker
- Subscribes to `test/#` topic
- Logs all received messages

### Service B (Producer)
- Connects to MQTT broker
- Publishes a test message every 5 seconds to `test/service-b` topic

## Configuration

### Environment Variables
- `MQTT_BROKER`: MQTT broker address (default: `mqtt://localhost:1883`)

## License

MIT

```
## Usfull links

[MQTT Essentials](https://www.hivemq.com/mqtt-essentials/)

[EMQX Documentation](https://www.emqx.io/docs/en/latest/)

[Eclipse Mosquitto](https://mosquitto.org/)

[MQTT with Postman](https://learning.postman.com/docs/sending-mqtt-messages/intro-to-mqtt/)

[NGINX API Gateway](https://docs.nginx.com/nginx/admin-guide/api-gateway/)
