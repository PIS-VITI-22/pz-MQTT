FROM python:3.11-slim

WORKDIR /app
COPY . .
RUN pip install paho-mqtt flask

EXPOSE 5000
CMD ["python", "logger.py"]
