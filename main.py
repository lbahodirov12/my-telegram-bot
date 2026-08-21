import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from openai import OpenAI

TELEGRAM_TOKEN = "8796626366:AAGfN0CehZbfj0ePSQ9UcQbGlI-uURiVt-k"
OPENAI_API_KEY = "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"

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
client = OpenAI(api_key=OPENAI_API_KEY)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Salom! Savolingizni bering, javob beraman.")

@dp.message()
async def chat_handler(message: types.Message):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": message.text}]
        )
        await message.answer(response.choices[0].message.content)
    except Exception as e:
        await message.answer(f"Xatolik: {e}")

async def main():
    print("Bot ishlayapti...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())