# Remind Me Bot

## Запуск через Docker Compose

1. Создайте `.env` из примера:

   ```powershell
   Copy-Item .env.example .env
   ```

2. Укажите токен Telegram-бота в `.env`:

   ```dotenv
   BOT_TOKEN=ваш_токен
   ```

3. Соберите и запустите бота:

   ```powershell
   docker compose up -d --build
   ```

4. Посмотрите логи:

   ```powershell
   docker compose logs -f bot
   ```

Остановка:

```powershell
docker compose down
```

Контейнер напрямую использует существующую базу `remind_bot.sqlite3` из корня
проекта. Новая база не создаётся.

## Запуск без Docker

Перед запуском задайте обязательную переменную `BOT_TOKEN`. При необходимости путь
к базе можно переопределить через `DB_URL`.
