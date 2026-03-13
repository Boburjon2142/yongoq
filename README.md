# Yongʻoq bargidan antiseptik vosita tayyorlash

Modern, ministry-grade Django web platform in Uzbek (Latin) for presenting public-health information about a walnut leaf based antiseptic product, dosage guidance, educational disease pages, recommendations, and pharmacy availability.

## Stack

- Python 3.10+ compatible
- Django
- SQLite
- Server-rendered HTML templates
- Custom CSS and JavaScript
- PythonAnywhere-ready WSGI structure

## Local setup

1. Create a Python 3.10 virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`.
4. Run `python manage.py migrate`.
5. Run `python manage.py seed_demo_data`.
6. Run `python manage.py createsuperuser`.
7. Start with `python manage.py runserver`.

## PythonAnywhere deployment

1. Create a Python 3.10 web app.
2. Upload this project to `/home/yourusername/yongok`.
3. Create and activate a virtualenv.
4. Install requirements: `pip install -r /home/yourusername/yongok/requirements.txt`
5. Run:
   - `python manage.py migrate`
   - `python manage.py seed_demo_data`
   - `python manage.py collectstatic --noinput`
6. Configure the WSGI file to point to `config.settings`.
7. Set static mapping `/static/` to `/home/yourusername/yongok/staticfiles`
8. Set media mapping `/media/` to `/home/yourusername/yongok/media`
9. Reload the web app.

Sample WSGI snippet:

```python
import os
import sys

path = '/home/yourusername/yongok'
if path not in sys.path:
    sys.path.append(path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

## Common issues

- `DisallowedHost`: update `ALLOWED_HOSTS` in `.env`
- Missing styles: rerun `collectstatic`
- Missing database tables: rerun `python manage.py migrate`
- Missing sample content: rerun `python manage.py seed_demo_data`

## Scaling notes

- Replace SQLite with PostgreSQL later in `DATABASES`
- Add caching for pharmacy search
- Add multilingual content support in future versions
