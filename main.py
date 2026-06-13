import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message


load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
  text = "Salom 🙋‍♀️, bu bot orqali ob-havo ma'lumotlarini bilib olishingiz mumkin💡\n Xohlagan shahar nomini yozing va ob-havosini bilib oling.⛅"
  await message.answer(text)

@dp.message(Command("help"))
async def command_help_handler(message: Message) -> None:
   await message.answer("Sizga qanday yordam kerak?")

@dp.message()
async def echo_all_handler(message: Message) -> None:
  city_name = message.text
if response.status_code == 200:
    data = response.json()['main']['temp']
    await message.answer("Bugun {city_name.capitalize()}da {data}° ob-havo")
    # print(response.json())
else:
    await message.answer("Shahar nomi topilmadi!")

# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())