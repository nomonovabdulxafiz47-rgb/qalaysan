import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# @BotFather dan olingan tokenni shu yerga qo'ying
TOKEN = "SIZNING_BOT_TOKENINGIZ"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# /start komandasi bosilganda
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Assalomu alaykum! Nima yordam beraman?")

# Boshqa har qanday xabar yuborilganda
@dp.message()
async def reply_all(message: types.Message):
    await message.answer("Nima yordam beraman?")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
