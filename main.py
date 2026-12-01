import asyncio
import logging
import os
import sys

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

# Завантажуємо змінні оточення з файлу .env
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# Ініціалізуємо диспетчер
dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: types.Message) -> None:
    """Обробник команди /start."""
    await message.answer(
        f"Привіт, {message.from_user.full_name}! Я ехо-бот для Лаби №7. Напиши мені будь-що."
    )


@dp.message()
async def echo_handler(message: types.Message) -> None:
    """Ехо-обробник: повертає копію будь-якого отриманого повідомлення."""
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Цей тип повідомлення не підтримується для копіювання.")


async def main() -> None:
    if not TOKEN or TOKEN == "your_telegram_bot_token_here":
        raise ValueError("Помилка: вкажіть реальний BOT_TOKEN у файлі .env!")

    bot = Bot(token=TOKEN)
    # Видаляємо старі вебхуки та пропускаємо накопичені повідомлення
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


# Обов'язкова точка входу в програму
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот зупинений.")
