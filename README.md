#  Bookshelf Manager (Web App)
Простое веб-приложение для учета личной библиотеки. Позволяет добавлять книги, менять статус чтения, ставить оценки и оставлять заметки. Данные сохраняются перманентно в SQLite.

##  Структура проекта
bookshelf-webapp/
├── main.py              # FastAPI сервер + логика работы с БД
├── templates/
│   └── index.html       # HTML-интерфейс (Bootstrap 5)
├── data/                # SQLite БД (создается автоматически при запуске)
├── artifacts/           # Скриншоты работы приложения
├── requirements.txt     # Зависимости Python
├── .gitignore           # Исключения для Git
└── README.md            # Документация
#  Запуск
### 1. Установка зависимостей
bash
pip install -r requirements.txt