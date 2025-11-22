from aiogram import Bot, Dispatcher, F,Router
import asyncio
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from AllRourtersForShoes import user_router

TOKEN = "8487114099:AAFZIFbRics1oZHOpNoW8Ia0hY-xAGFrN6s"
bot = Bot(token=TOKEN)
dp = Dispatcher()
dp.include_router(user_router)

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())