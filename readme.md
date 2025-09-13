# 📊 Resume & Job Description Analyzer (Dash App)

Веб-приложение на **Dash**, которое позволяет анализировать резюме и вакансии.  
Поддерживается загрузка файлов разных форматов (**PDF, DOCX, TXT**), их парсинг, сохранение результатов в Excel и скачивание готовой таблицы.

---

## 🚀 Функционал

- ✍️ Ввод и сохранение описания вакансии (`Job Description`)
- 📂 Загрузка нескольких резюме в формате `.pdf`, `.docx`, `.txt`
- 🔎 Автоматическое извлечение текста из файлов
- 📊 Формирование **Excel-таблицы** с содержимым резюме
- ⬇️ Возможность скачать итоговый Excel-файл
- 🗂️ Все загруженные данные сохраняются в папку `uploads`

---

## 🛠️ Стек технологий

- [Dash](https://dash.plotly.com/) — фронтенд и бэкенд
- [Pandas](https://pandas.pydata.org/) — работа с данными
- [OpenPyXL](https://openpyxl.readthedocs.io/) — работа с Excel
- [python-docx](https://python-docx.readthedocs.io/) — парсинг DOCX
- [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/) — извлечение текста из PDF
- [Docker](https://www.docker.com/) — контейнеризация

---

## ⚙️ Установка и запуск

### 1. Локальный запуск

```bash
# Установить зависимости
pip install -r requirements.txt

# Запустить приложение
python app.py
Приложение будет доступно по адресу:
👉 http://127.0.0.1:8050
```

### 2. Запуск в Docker

```bash
# Собрать образ
docker build -t dash-cv-app .

# Запустить контейнер
docker run -d -p 8050:8050 dash-cv-app
```

Теперь приложение доступно в браузере:
👉 http://localhost:8050

### 📂 Структура проекта

```
├── app.py              # Основное приложение Dash
├── requirements.txt    # Python-зависимости
├── Dockerfile          # Docker-образ
├── uploads/            # Загружаемые резюме и выходные файлы
└── README.md           # Документация
```

## 📸 Скриншот интерфейса

![Интерфейс приложения](screenshot/screenshot.jpg)
