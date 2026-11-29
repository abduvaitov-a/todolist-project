<div align="center">

# ✅ ToDo

**Планировщик задач на Django: приоритеты, сроки, поиск, статистика и тёмная тема**

[![tests](https://github.com/abduvaitov-a/todolist-project/actions/workflows/tests.yml/badge.svg)](https://github.com/abduvaitov-a/todolist-project/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2_LTS-092E20?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)

<img src="screenshots/tasks-light.png" alt="Главная страница" width="720">

</div>

---

## 📋 Содержание

- [Возможности](#-возможности)
- [Скриншоты](#-скриншоты)
- [Стек](#-стек)
- [Быстрый старт](#-быстрый-старт)
- [Как устроен код](#-как-устроен-код)
- [Решения, о которых стоит знать](#-решения-о-которых-стоит-знать)
- [Что можно развить дальше](#-что-можно-развить-дальше)

## ✨ Возможности

| | |
|---|---|
| 🔐 **Аккаунты** | Регистрация, вход и выход; проверка надёжности пароля; каждый видит только свои задачи |
| 📝 **Задачи** | Заголовок, описание, приоритет (низкий / средний / высокий) и срок |
| ⏰ **Просрочка** | Задачи с прошедшим сроком подсвечиваются красным |
| 🔍 **Поиск и фильтры** | Поиск по тексту, вкладки «Все / В работе / Готово» |
| 📊 **Статистика** | Прогресс-бар и счётчики: всего, в работе, готово, просрочено |
| ⚡ **Быстрые действия** | Отметка о выполнении в один клик, «Очистить выполненные» |
| 🗑️ **Безопасное удаление** | Отдельная страница подтверждения |
| 🌗 **Темы** | Светлая и тёмная, выбор запоминается |
| 📱 **Адаптивность** | Удобно на телефоне |
| 🧪 **Тесты** | 24 автотеста, запуск в GitHub Actions при каждом push |
| 🐳 **Docker** | Запуск одной командой |

## 📸 Скриншоты

<table>
  <tr>
    <td align="center"><b>Светлая тема</b></td>
    <td align="center"><b>Тёмная тема</b></td>
  </tr>
  <tr>
    <td><img src="screenshots/tasks-light.png" alt="Светлая тема"></td>
    <td><img src="screenshots/tasks-dark.png" alt="Тёмная тема"></td>
  </tr>
  <tr>
    <td align="center"><b>Новая задача с приоритетом и сроком</b></td>
    <td align="center"><b>Фильтр «Готово»</b></td>
  </tr>
  <tr>
    <td><img src="screenshots/add-task.png" alt="Добавление задачи"></td>
    <td><img src="screenshots/filter-done.png" alt="Фильтр выполненных"></td>
  </tr>
  <tr>
    <td align="center"><b>Редактирование</b></td>
    <td align="center"><b>Подтверждение удаления</b></td>
  </tr>
  <tr>
    <td><img src="screenshots/edit.png" alt="Редактирование"></td>
    <td><img src="screenshots/delete.png" alt="Удаление"></td>
  </tr>
  <tr>
    <td align="center"><b>Вход</b></td>
    <td align="center"><b>Регистрация</b></td>
  </tr>
  <tr>
    <td><img src="screenshots/login.png" alt="Вход"></td>
    <td><img src="screenshots/register.png" alt="Регистрация"></td>
  </tr>
</table>

<div align="center">
  <b>Мобильная версия</b><br><br>
  <img src="screenshots/mobile-light.png" alt="Телефон, светлая тема" width="260">
  &nbsp;&nbsp;
  <img src="screenshots/mobile-dark.png" alt="Телефон, тёмная тема" width="260">
</div>

## 🛠 Стек

| Слой | Технологии |
|------|------------|
| Backend | Python 3.12, Django 5.2 LTS |
| База данных | SQLite |
| Frontend | Django Templates, Bootstrap 5.3, Bootstrap Icons, немного JavaScript для темы |
| Тесты и CI | Django TestCase, GitHub Actions |
| Инфраструктура | Docker, Docker Compose |

## 🚀 Быстрый старт

### Локально

```bash
git clone https://github.com/abduvaitov-a/todolist-project.git
cd todolist-project

python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux / macOS

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # необязательно, для /admin
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ и зарегистрируйтесь.

### Через Docker

```bash
docker compose up --build
```

Миграции применяются автоматически, приложение откроется на http://localhost:8000/.

### Тесты

```bash
python manage.py test
```

### Переменные окружения

Для локального запуска ничего настраивать не нужно. Для продакшена задайте переменные, пример есть в [.env.example](.env.example):

| Переменная | По умолчанию | Назначение |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev-ключ | Секретный ключ, в продакшене обязателен свой |
| `DJANGO_DEBUG` | `true` | Режим отладки |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Разрешённые домены через запятую |
| `DJANGO_TIME_ZONE` | `UTC` | Часовой пояс: от него зависит, что считается «просрочено» |

## 🧭 Как устроен код

```
todolist-project/
├── todolist_project/          # настройки всего проекта
│   ├── settings.py            # конфигурация, переменные окружения
│   └── urls.py                # корневые маршруты: /admin/ и приложение task
└── task/                      # приложение «Задачи», вся логика здесь
    ├── models.py              # модель Task
    ├── forms.py               # формы задачи, регистрации и входа
    ├── views.py               # обработчики страниц
    ├── urls.py                # маршруты приложения
    ├── admin.py               # настройка админки
    ├── tests.py               # автотесты
    ├── migrations/            # история изменений схемы БД
    ├── static/task/           # style.css и theme.js
    └── templates/task/        # HTML-шаблоны
        ├── base.html            # общий каркас: навбар, сообщения, CSS/JS
        ├── includes/field.html  # одно поле формы с ошибками, переиспользуется везде
        ├── task_list.html       # главная страница
        ├── task_form.html       # редактирование
        ├── task_confirm_delete.html
        ├── login.html
        └── register.html
```

> 💡 Читать код удобнее всего в таком порядке: `models.py` → `urls.py` → `views.py` → `templates/task/task_list.html`.

### Путь запроса на примере «отметить задачу выполненной»

```mermaid
sequenceDiagram
    actor U as Пользователь
    participant URL as task/urls.py
    participant V as views.toggle_task
    participant DB as База данных
    U->>URL: POST /tasks/5/toggle/ (с CSRF-токеном)
    URL->>V: вызывает функцию
    V->>V: @login_required, @require_POST
    V->>DB: get_object_or_404(Task, pk=5, user=request.user)
    DB-->>V: задача (или 404, если она чужая)
    V->>DB: is_completed = not is_completed, save()
    V-->>U: redirect обратно, фильтры сохранены
```

1. Пользователь нажимает кружок рядом с задачей. Это кнопка внутри `<form method="post">` с CSRF-токеном.
2. `task/urls.py` сопоставляет `/tasks/5/toggle/` с функцией `views.toggle_task`.
3. `@login_required` пускает только вошедших, `@require_POST` отклоняет GET (ответ 405).
4. `get_object_or_404(Task, pk=pk, user=request.user)` ищет задачу **только среди задач текущего пользователя**. Чужая задача даёт 404.
5. Статус меняется, пользователь возвращается на ту же страницу с теми же фильтрами (адрес из поля `next` проверяется на безопасность).

### Модель данных

```python
class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    priority = models.PositiveSmallIntegerField(choices=Priority.choices, default=Priority.MEDIUM)
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['is_completed', '-priority', '-created_at']
        indexes = [models.Index(fields=['user', 'is_completed'])]
```

### Маршруты

| URL | Метод | Описание |
|-----|-------|----------|
| `/` | GET, POST | Список задач (`?status=active\|done`, `?q=поиск`) и добавление |
| `/tasks/<id>/edit/` | GET, POST | Редактирование |
| `/tasks/<id>/toggle/` | POST | Переключить «выполнено» |
| `/tasks/<id>/delete/` | GET, POST | Подтверждение (GET) и удаление (POST) |
| `/tasks/clear-completed/` | POST | Удалить все выполненные |
| `/register/`, `/login/` | GET, POST | Регистрация и вход |
| `/logout/` | POST | Выход |
| `/admin/` | | Админка Django |

## 🔒 Решения, о которых стоит знать

- **Изменяющие действия только через POST.** Переключение статуса и удаление не срабатывают по обычной ссылке: GET-запросы должны быть безопасными, а POST защищён CSRF-токеном.
- **Изоляция данных.** Каждый запрос к задаче фильтруется по `user=request.user`, владелец задачи берётся из сессии, а не из формы.
- **Защита от open redirect.** Параметр `next` проверяется через `url_has_allowed_host_and_scheme`.
- **Статистика одним запросом.** `aggregate()` с `Count(..., filter=Q(...))` вместо нескольких `.count()`.
- **Встроенные `LoginView` / `LogoutView`.** Своя только регистрация.
- **Логика рядом с данными.** «Просрочена ли задача» — свойство модели `is_overdue`, шаблон только выводит результат.
- **Секреты не в коде.** `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` читаются из переменных окружения.

## 🌱 Что можно развить дальше

- REST API на Django REST Framework
- PostgreSQL вместо SQLite (заодно поиск без учёта регистра для кириллицы: в SQLite `icontains` не учитывает регистр только для латиницы)
- Пагинация, категории или теги, сортировка перетаскиванием
- Деплой с gunicorn + nginx
