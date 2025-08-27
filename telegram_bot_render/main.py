import logging
from aiogram import Bot, Dispatcher, executor, types
import os

# Bot tokenini Render environment variables ichidan oladi
TOKEN = "7518607053:AAGyaztD11jE1cn2Ruae7Wutp01-G6KaBCU"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start_command(message: types.Message):
    await message.answer("Salom 👋 Men Render’da 24/7 ishlaydigan botman!")

@dp.message_handler()
async def echo(message: types.Message):
    await message.answer(f"Siz yozdingiz: {message.text}")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
