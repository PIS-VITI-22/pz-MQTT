FROM python:3.11-slim

WORKDIR /app

RUN pip install flask paho-mqtt

COPY app.py .

CMD ["python", "app.py"]