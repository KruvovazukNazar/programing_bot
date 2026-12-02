import asyncio
import os

from aiogram import Bot, Dispatcher, types
from dotenv import load_dotenv

load_dotenv()
dp = Dispatcher()


@dp.message()
async def echo(m: types.Message):
    await m.copy_to(m.chat.id)


asyncio.run(dp.start_polling(Bot(os.getenv("BOT_TOKEN"))))
