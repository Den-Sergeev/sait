import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import Message

from generator import generate_website


# Фикс сетевых проблем Windows
asyncio.set_event_loop_policy(
    asyncio.WindowsSelectorEventLoopPolicy()
)


BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 Привет!\n\n"
        "Напиши описание сайта,\n"
        "и я сгенерирую HTML файл."
    )


@dp.message()
async def generate(message: Message):
    try:
        await message.answer("⏳ Генерирую сайт...")

        html = generate_website(message.text)

        file_name = "site.html"

        with open(file_name, "w", encoding="utf-8") as f:
            f.write(html)

        await message.answer_document(
            types.FSInputFile(file_name)
        )

    except Exception as e:
        await message.answer(
            f"❌ Ошибка:\n{e}"
        )


async def main():
    print("Bot started")

    await bot.delete_webhook(
        drop_pending_updates=True
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())