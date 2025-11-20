# Используем slim-образ Python
FROM python:3.12-slim

# Устанавливаем зависимости для сборки
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Рабочая директория
WORKDIR /app

# Копируем requirements и ставим зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем приложение
COPY app ./app

# Копируем .env (если нужно, можно и через docker-compose env_file)
COPY .env .

# Запуск бота как модуля
CMD ["python", "-m", "app.bot"]


#FROM python:3.12-slim
#
## Устанавливаем зависимости
#RUN apt-get update && apt-get install -y \
#    build-essential \
#    && rm -rf /var/lib/apt/lists/*
#
#WORKDIR /app
#
#COPY requirements.txt .
#RUN pip install --no-cache-dir -r requirements.txt
#
#COPY app ./app
#
#CMD ["python", "-m", "app.bot"]
#
#
##CMD ["python", "app/bot.py"]





#FROM python:3.12-slim
#
## Устанавливаем зависимости OS
#RUN apt-get update && apt-get install -y \
#    build-essential \
#    && rm -rf /var/lib/apt/lists/*
#
#WORKDIR /app
#
## Копируем requirements
#COPY requirements.txt .
#
#RUN pip install --no-cache-dir -r requirements.txt
#
## Копируем всё приложение
#COPY app ./app
#COPY .env ./
#
#CMD ["python", "app/bot.py"]

































#FROM python:3.13-slim
#
## установить зависимости системы (если нужны)
#RUN apt-get update && apt-get install -y --no-install-recommends \
#    build-essential \
# && rm -rf /var/lib/apt/lists/*
#
#WORKDIR /app
#
## копируем только файлы, нужные для установки зависимостей
#COPY requirements.txt .
#
#RUN pip install --no-cache-dir -r requirements.txt
#
## Копируем приложение
#COPY . .
#
## Переменные окружения можно передать при запуске контейнера
#ENV PYTHONUNBUFFERED=1
#
#CMD ["python", "app/bot.py"]
#
