# Independent verification

1. Install requirements, run `python manage.py migrate`, then `python manage.py test`.
2. Run `python manage.py collectstatic --noinput` and start `python manage.py runserver`; confirm `GET /health` returns `status: ok` and `/` renders.
3. Exercise note create, read, list, update, and delete through `/api/notes`; confirm invalid title is 422, malformed JSON is 400, and deleted/missing ID is 404.
4. For the container, build with `docker build -t studyshelf .` and run with a persistent mount at `/app/data`; create a note, restart the container with the same mount, and confirm it remains.
