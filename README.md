# PracticHexlet — Простой Django CRUD для статей

[![Python](https://img.shields.io/badge/python-3.12-blue?logo=python\&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-6.0-green?logo=django\&logoColor=white)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

---

## Описание

Простой проект на **Django**, который позволяет:

* Создавать статьи через HTML-форму
* Просматривать все статьи на одной странице
* Сохранять статьи в базе данных SQLite
* Использовать красивый кастомный CSS для формы и списка статей

Проект реализует базовый **CRUD** (Create и Read). В админке Django доступны все статьи для управления.

---

## Структура проекта

```
PracticHexlet/
│
├── blog/                  # Приложение для работы со статьями
│   ├── migrations/        # Миграции базы данных
│   ├── templates/blog/    # HTML-шаблоны
│   │   └── article_form.html
│   ├── admin.py           # Регистрация модели Article
│   ├── models.py          # Модель Article
│   ├── views.py           # View для формы и списка статей
│   ├── forms.py           # Django ModelForm для Article
│
├── PracticHexlet/         # Основной проект Django
│   ├── settings.py        # Настройки проекта
│   ├── urls.py            # Основные маршруты
│   └── wsgi.py
│
├── db.sqlite3             # SQLite база данных
├── manage.py              # Скрипт управления проектом
├── .gitignore             # Игнорируемые файлы Git
└── README.md              # Этот файл
```

---

## Как запустить проект

1. Клонируйте репозиторий:

```bash
git clone <URL репозитория>
cd PracticHexlet
```

2. Создайте и активируйте виртуальное окружение:

```bash
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

3. Установите зависимости:

```bash
pip install django==6.0.1
```

4. Примените миграции:

```bash
python manage.py migrate
```

5. Создайте суперпользователя (для админки):

```bash
python manage.py createsuperuser
```

6. Запустите сервер:

```bash
python manage.py runserver
```

7. Перейдите в браузере:

* Форма и список статей: `http://127.0.0.1:8000/articles/create/`
* Админка: `http://127.0.0.1:8000/admin/`

---

## Функционал кода

### `models.py`

* Содержит модель `Article` с полями:

  * `title` — заголовок статьи
  * `content` — текст статьи
  * `published_at` — дата публикации (авто-заполнение)

### `forms.py`

* `ArticleForm` — ModelForm для удобного рендеринга HTML-формы

### `views.py`

* `article_create`:

  * Обрабатывает POST-запрос для создания статьи
  * Рендерит форму и список всех статей из БД
  * Сортирует статьи по дате публикации (новые сверху)

### `templates/blog/article_form.html`

* Содержит **HTML-форму с кастомным CSS**
* Ниже формы отображает список всех статей
* Обрабатывает ошибки валидации и выводит их аккуратно

### `admin.py`

* Регистрация модели `Article` в админке Django для управления записями

---

## Лицензия

MIT License
