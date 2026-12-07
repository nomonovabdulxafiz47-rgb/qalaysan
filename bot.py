import os
import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Tokenni Render Environment Variables dan oladi
TOKEN = os.getenv("9173806330:AAFqoifwq_be76wigq81Hw-6JnTdCNrFg8U")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Assalomu alaykum! Nima yordam beraman?")

@dp.message()
async def reply_all(message: types.Message):
    await message.answer("Nima yordam beraman?")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
