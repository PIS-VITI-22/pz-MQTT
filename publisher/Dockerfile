# Беремо легку версію Python
FROM python:3.9-slim

# Щоб бачити принти в консолі миттєво
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Спочатку бібліотеки (для кешування)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Потім код
COPY src/ .

# Команда запуску
CMD ["python", "main.py"]