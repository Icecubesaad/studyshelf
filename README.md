# StudyShelf

A Django notes shelf with a server-rendered home page and full JSON CRUD. Includes a standard SQLite database and static CSS; all sample content is synthetic.

## Run locally

Requires Python 3.11+.

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://localhost:8000. Run tests with `python manage.py test`. Gather static files with `python manage.py collectstatic --noinput`.

## Configuration

- `DB_PATH`: SQLite file path, defaults to `db.sqlite3` in the project directory.
- `SECRET_KEY`: Django signing key; the local fallback is a clearly marked non-secret development placeholder. Set a private random value outside development.
- `DEBUG`: defaults to `false`.
- `ALLOWED_HOSTS`: comma-separated host names; local defaults include localhost and loopback.

## API

`GET /health`; `GET/POST /api/notes`; `GET/PUT/DELETE /api/notes/{id}`. Notes require a nonblank title up to 120 characters and text content up to 10000 characters. Invalid JSON returns 400; invalid fields return 422; missing notes return 404.
