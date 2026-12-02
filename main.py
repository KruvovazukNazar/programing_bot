import asyncio
import os

from aiogram import Bot, Dispatcher, types
from dotenv import load_dotenv

load_dotenv()
dp = Dispatcher()


@dp.message()
async def echo(m: types.Message):
    await m.copy_to(m.chat.id)


async def main():
    await dp.start_polling(Bot(os.getenv("BOT_TOKEN")))


if __name__ == "__main__":
    asyncio.run(main())
