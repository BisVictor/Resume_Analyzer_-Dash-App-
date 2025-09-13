# Используем официальный образ Python
FROM python:3.10-slim

# Устанавливаем зависимости для работы с PDF и DOCX
RUN apt-get update && apt-get install -y \
    build-essential \
    libpoppler-cpp-dev \
    pkg-config \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем файл зависимостей (создай requirements.txt)
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем проект в контейнер
COPY . .

# Создаём папку для загрузок (на всякий случай)
RUN mkdir -p uploads

# Указываем порт, который будет слушать Dash (по умолчанию 8050)
EXPOSE 8050

# Запускаем приложение
CMD ["python", "app.py"]
