# Django Blog App

A small multi-user blog built with Django. People can register, log in, and write posts. Everyone can read posts, but only the author of a post can edit or delete it.

I built it as a learning project to get hands-on with Django's class-based views, the built-in auth system, signals and form handling.

It follows Corey Schafer's [Django blog tutorial](https://github.com/CoreyMSchafer/code_snippets/tree/master/Django_Blog).

![Home page with demo posts](docs/screenshot.png)

## Features

- Register, log in, log out, and update your username and email
- Create, read, update and delete posts
- Login required for writing, and author-only checks for editing and deleting
- A profile record is created automatically for every new user (Django signal)
- Django admin for managing posts and profiles

## Stack

- Python 3.10+ and Django 5.2 LTS
- SQLite
- django-crispy-forms with the Bootstrap 4 template pack
- Bootstrap 4 from a CDN

## Run it locally

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

$env:DJANGO_SECRET_KEY = python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
$env:DJANGO_DEBUG = "True"

python manage.py migrate
python manage.py runserver
```

On macOS or Linux, activate with `source .venv/bin/activate` and use `export NAME=value` for the variables.

Then open http://127.0.0.1:8000/. To use the admin at `/admin/`, run `python manage.py createsuperuser` first.

### Environment variables

| Name | Needed | What it does |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Yes | Django's signing key. The app won't start without it. |
| `DJANGO_DEBUG` | No | `True` for local development. Off by default. |
| `DJANGO_ALLOWED_HOSTS` | When debug is off | Comma separated host names, for example `blog.example.com`. |

`.env.example` lists the same names. Django doesn't load `.env` files on its own, so set them in your shell.

## Tests

```powershell
python manage.py test
```

The tests use a temporary in-memory database and need no internet.

## Known limits

- Set up for local development. There's no production static file or database config.
- No pagination, comments, search, image uploads or password reset.
- The sidebar and the About page are placeholders.
- Bootstrap loads from a CDN, so pages look unstyled offline.
