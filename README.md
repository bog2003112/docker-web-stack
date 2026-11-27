# Docker web stack

A small Flask service behind Nginx with PostgreSQL. The database is not exposed to the host. Data is kept in a named volume.

## Run

```bash
cp .env.example .env
docker compose up -d --build
curl http://localhost:8080/health
docker compose logs -f
docker compose down
```

Use a URL-safe password in .env. The sample password is for local testing only. The health endpoint checks the database connection.

## Русский

Учебный стенд Flask + PostgreSQL + Nginx. Запуск через Docker Compose, проверка доступности базы через /health. Для удаления данных используйте docker compose down -v. В CI проверяется запуск всего стека.
