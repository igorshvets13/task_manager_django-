# Task Manager API (Django + DRF)

REST API для управления задачами. Переписал с FastAPI на Django как учебный проект.

## Стек
- Python 3.11+
- Django 5.0
- Django REST Framework
- JWT-аутентификация (SimpleJWT)
- SQLite (для разработки)

## Запуск

```bash
pip install -r requirements.txt

python manage.py migrate
python manage.py create_roles
python manage.py runserver
```

## Эндпоинты

### Аутентификация
| Метод | URL | Описание |
|-------|-----|----------|
| POST | /auth/register/ | Регистрация |
| POST | /auth/login/ | Логин, возвращает JWT |
| GET  | /auth/me/ | Текущий пользователь |
| POST | /auth/refresh/ | Обновить токен |

### Задачи (требуется токен)
| Метод | URL | Описание |
|-------|-----|----------|
| GET | /tasks/ | Список задач |
| POST | /tasks/ | Создать задачу |
| GET | /tasks/{id}/ | Получить задачу |
| PUT | /tasks/{id}/ | Обновить задачу |
| DELETE | /tasks/{id}/ | Удалить задачу |

## Роли
- **admin** — видит и управляет всеми задачами
- **manager** — видит только свои задачи
- **viewer** — видит только свои задачи (роль по умолчанию)

## Пример запроса

```bash
# Регистрация
curl -X POST http://localhost:8000/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "first_name": "Игорь", "last_name": "Швец", "password": "secret123", "password_repeat": "secret123"}'

# Создание задачи
curl -X POST http://localhost:8000/tasks/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Моя задача", "description": "Описание", "status": "todo"}'
```
# task_manager_django-
