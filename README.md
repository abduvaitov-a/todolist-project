# To-Do List — планировщик задач на Django

Веб-приложение для управления личными задачами: регистрация и вход, создание, редактирование, отметка о выполнении и удаление задач. Каждый пользователь видит только свои задачи.

![Список задач](screenshots/tasks.png)

## Возможности

- Регистрация и авторизация пользователей (Django Auth)
- Создание задач с заголовком и описанием
- Отметка задачи как выполненной и возврат в работу
- Редактирование и удаление задач (с подтверждением)
- Выполненные задачи автоматически опускаются вниз списка и зачёркиваются
- Изоляция данных: доступ к чужим задачам закрыт (`get_object_or_404(..., user=request.user)`)
- Адаптивная вёрстка на Bootstrap 5 — удобно и на телефоне
- Запуск в Docker одной командой

## Стек

| Слой | Технологии |
|------|------------|
| Backend | Python 3, Django 4.2 |
| База данных | SQLite |
| Frontend | Django Templates, Bootstrap 5, Bootstrap Icons |
| Инфраструктура | Docker, Docker Compose |

## Скриншоты

| Вход | Регистрация |
|------|-------------|
| ![Вход](screenshots/login.png) | ![Регистрация](screenshots/register.png) |

| Редактирование задачи | Мобильная версия |
|-----------------------|------------------|
| ![Редактирование](screenshots/edit.png) | <img src="screenshots/mobile.png" alt="Мобильная версия" width="300"> |

## Быстрый старт

### Локально

```bash
git clone https://github.com/abduvaitov-a/todolist-project.git
cd todolist-project

python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # необязательно, для доступа к /admin
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ и зарегистрируйтесь.

### Через Docker

```bash
docker compose up --build
```

Миграции применяются автоматически, приложение будет доступно на http://localhost:8000/.

## Структура проекта

```
todolist-project/
├── manage.py
├── requirements.txt
├── dockerfile
├── docker-compose.yml
├── todolist_project/      # настройки проекта (settings, urls, wsgi/asgi)
└── task/                  # приложение задач
    ├── models.py          # модель Task
    ├── forms.py           # TaskForm, RegisterForm
    ├── views.py           # CRUD задач, регистрация, вход/выход
    ├── urls.py
    ├── admin.py
    ├── migrations/
    └── templates/task/    # base, task_list, task_form, login, register
```

## Модель данных

```python
class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['is_completed', '-created_at']
```

## Маршруты

| URL | Описание |
|-----|----------|
| `/` | Список задач и форма добавления (требуется вход) |
| `/edit/<id>/` | Редактирование задачи |
| `/toggle/<id>/` | Переключение статуса «выполнено» |
| `/delete/<id>/` | Удаление задачи |
| `/register/` | Регистрация |
| `/login/`, `/logout/` | Вход и выход |
| `/admin/` | Панель администратора Django |
