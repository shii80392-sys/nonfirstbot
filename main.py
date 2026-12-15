import os
import asyncio
import logging
from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from simpleeval import simple_eval
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command, CommandStart

load_dotenv()

token = os.getenv("BOT_TOKEN")
dp = Dispatcher()


@dp.message(CommandStart())
async def on_startup(message: Message):
    await message.answer("+rescpect")


@dp.message(Command("help"))
async def on_help(message: Message):
    await message.answer("лол тип че тебе надо ")


@dp.message(Command("about"))
async def on_about(message: Message):
    await message.reply("лол я типо крутой")


@dp.message(Command("time"))
async def on_time(message: Message):
    tz = ZoneInfo("Asia/Tashkent")
    now = datetime.now(tz).strftime("%H:%M:%S")
    await message.reply(now)


@dp.message(F.photo)
async def get_photo(message: Message):
    gif = FSInputFile("sigma.gif")
    await message.answer_animation(gif)


@dp.message(F.sticker)
async def on_sticker(message: Message):
    await message.answer_sticker(message.sticker.file_id)


@dp.message(F.text.regexp(r'^[\d\s\+\-\*\/\.]+$'))
async def calc(message: Message):
    try:
        res = simple_eval(message.text)
        await message.answer(f"ответ: {res}")
    except Exception:
        await message.answer("лол напиши правильно хоть")



@dp.message(F.text)
async def get_text(message: Message):
    if message.text in ("salom"):
        await message.reply("va alaykum assalom")
    elif message.text == "Nima gap":
        await message.reply("Normaldi brat")
    else:
        await message.reply("😭")


async def main1():
    bot = Bot(token=token)
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main1())
