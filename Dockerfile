FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 DB_PATH=/app/data/studyshelf.sqlite3
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN python manage.py test && python manage.py collectstatic --noinput
RUN mkdir -p /app/data && groupadd -r app && useradd -r -g app app && chown -R app:app /app
USER app
EXPOSE 8000
CMD ["sh", "-c", "python manage.py migrate --noinput && gunicorn studyshelf.wsgi:application --bind 0.0.0.0:8000"]
