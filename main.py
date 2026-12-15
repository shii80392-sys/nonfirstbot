import os
import asyncio
import logging
from aiogram import Bot, Dispatcher, F



from dotenv import load_dotenv
from aiogram.types import Message, FSInputFile
from aiogram import Dispatcher, Bot
from aiogram.filters import Command, CommandStart

load_dotenv()

token = os.getenv("BOT_TOKEN")
dp = Dispatcher()


@dp.message(CommandStart())
async def on_startup(message: Message):
    await message.answer("+rescpect")


@dp.message(Command("help"))
async def on_help(message: Message):
    await message.answer("Лол тип че тебе надо ")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text == "hi" or message.text == "salom":
        await message.reply("Hi lol")
    elif message.text == "Nima gap":
        await message.reply("Normaldi brat")
    else:
        await message.reply("😭")


@dp.message(F.photo)
async def get_photo(message: Message):
    gif = FSInputFile("sigma.gif")
    await message.answer_animation(gif)


async def main1():
    bot = Bot(token=token)
    await dp.start_polling(bot)



if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main1())











