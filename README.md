# Лабораторна робота №7: Telegram Ехо-бот

## Запуск проєкту

1. Вставте ваш токен від `@BotFather` у файл `.env`:
   ```env
   BOT_TOKEN=ваш_токен
   ```
2. Створіть та активуйте віртуальне середовище:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```
3. Встановіть залежності:
   ```bash
   pip install -r requirements.txt
   ```
4. Запустіть бота:
   ```bash
   python main.py
   ```
