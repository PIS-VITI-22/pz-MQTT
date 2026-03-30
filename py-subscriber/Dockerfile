FROM python:3.9-slim
RUN pip install paho-mqtt
COPY subscriber.py .
CMD ["python", "subscriber.py"]