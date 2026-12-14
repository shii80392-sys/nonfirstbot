import os
import asyncio
import logging


from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Dispatcher, Bot
from aiogram.filters import Command, CommandStart

load_dotenv()

token = os.getenv("BOT_TOKEN")
dp = Dispatcher()


@dp.message(CommandStart())
async def on_startup(message: Message):
    await message.answer("")



async def main():
    bot = Bot(token=token)
    await dp.start_polling(bot) 



if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())


