# Лабораторна робота 2 - FastAPI + PostgreSQL + Docker

## Опис
REST API для управління бібліотекою книг з використанням PostgreSQL, SQLAlchemy та Docker.

### Виконані вимоги
- ✅ Дані зберігаються в реляційній базі **PostgreSQL**
- ✅ Використано **SQLAlchemy 2.0 (async)**
- ✅ Реалізовано **Limit-Offset пагінацію** в ендпоінті `GET /books`
- ✅ База даних і API запущені в **окремих Docker контейнерах**
- ✅ Збережена чиста архітектура (repository + service + schemas)
- ✅ Підтримка фільтрації (`status`, `author`) та сортування (`title`, `year`)

## Структура проекту
fastapi-library-lab-2/
├── app/
│   ├── main.py
│   ├── api/books.py
│   ├── schemas/book.py
│   ├── models/book.py
│   ├── repository/book_repository.py
│   ├── services/book_service.py
│   ├── database.py
│   └── core/config.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

## Як запустити

```powershell
# Запуск проекту
docker compose up -d --build

# Перегляд логів (якщо потрібно)
docker compose logs -f library_api

Документація API: http://127.0.0.1:8000/docs

Основні ендпоінти

GET /books/?limit=10&offset=0 — отримання книг з пагінацією
POST /books/ — додати книгу
GET /books/{id} — отримати книгу за ID
DELETE /books/{id} — видалити книгу

Підтримувані query-параметри для GET /books/:

limit, offset — пагінація
status=available або status=issued
author=Шевченко
sort_by=title або sort_by=year
sort_order=asc / sort_order=desc

Перевірка роботи
Рекомендується перевіряти функціональність через Swagger UI (/docs):

Додати кілька книг з різними статусами
Перевірити пагінацію, фільтрацію та сортування
Перевірити GET за ID та DELETE

Тести не включені в репозиторій, оскільки вони вимагають запущеного Docker середовища. Основна перевірка проводиться через Swagger.