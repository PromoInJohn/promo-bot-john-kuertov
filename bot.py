import os
import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

dp = Dispatcher()

info_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="ℹ️ Информация")]
    ],
    resize_keyboard=True
)

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎁 Получить промокод")],
        [KeyboardButton(text="⭐ Получить промокод автора")],
        [KeyboardButton(text="🏆 Official TG Channel")],
        [KeyboardButton(text="ℹ️ Информация")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 Добро пожаловать!\n\nПеред использованием ознакомьтесь с информацией.",
        reply_markup=info_keyboard
    )

@dp.message(F.text == "ℹ️ Информация")
async def info(message: Message):
    await message.answer(
        "📖 Здесь будут правила и информация о боте.\n\nНажмите кнопку ниже для продолжения.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[[KeyboardButton(text="✅ Продолжить")]],
            resize_keyboard=True
        )
    )

@dp.message(F.text == "✅ Продолжить")
async def menu(message: Message):
    await message.answer(
        "🏠 Главное меню",
        reply_markup=main_keyboard
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
