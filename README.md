# LEMUR — сервис коротких ссылок

Сервиса сокращения ссылок **LEMUR** и FastAPI-бэкенд.

## Запуск
 
1. Поднять PostgreSQL:

```bash
cp .env.dist .env
docker compose up -d
```

2. Применить миграции:

```bash
export $(grep -v '^#' .env | xargs)
alembic revision --autogenerate -m "First migration"
alembic upgrade head
```

1. Запустить бэкенд:

```bash
uvicorn --factory app.main:get_app --reload
```

## Контракт API

### `POST /api/shorten`

Запрос:

```json
{
  "url": "https://example.com/very/long/path?utm_source=test"
}
```

Успешный ответ (`200`):

```json
{
  "shortUrl": "https://example.com/x7k9p"
}
```

Ошибка (`400` или `422`):

```json
{
  "error": "Invalid URL format"
}
```

### `GET /{code}`

Находит исходный URL, увеличивает счётчик переходов и отвечает редиректом `302 Found`. Если кода нет — `404 Not Found`.

```json
{
  "LongUrl": "https://example.com/very/long/path?utm_source=test"
}
```

### `GET /api/stats/{code}` (пока нериализовано)

```json
{
  "clicks": 12,
  "createdAt": "2026-12-16T12:00:00Z",
  "originalUrl": "https://example.com/very/long/path?utm_source=test"
}
```

