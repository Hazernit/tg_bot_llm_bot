FROM python:3.13-slim

# установить зависимости системы (если нужны)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# копируем только файлы, нужные для установки зависимостей
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Копируем приложение
COPY . .

# Переменные окружения можно передать при запуске контейнера
ENV PYTHONUNBUFFERED=1

CMD ["python", "app/bot.py"]

