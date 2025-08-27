import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

# Token
TOKEN = "8470439648:AAFownUZnk7zYZ5dZeZbcurbgfaxffARPwk"

# Dispatcher
dp = Dispatcher()

# Intervyu savollari
questions = [
    "1️⃣ Ismingiz nima?",
    "2️⃣ Necha yoshdasiz?",
    "3️⃣ Qaysi sohada ishlamoqchisiz?",
    "4️⃣ Qaysi texnologiyalarni bilasiz?",
    "5️⃣ O‘zingiz haqingizda qisqacha gapirib bering."
]

# Foydalanuvchi holatini saqlash
user_states = {}   # user_id -> index
user_answers = {}  # user_id -> javoblar


@dp.message(Command("start"))
async def start_command(msg: Message):
    user_id = msg.from_user.id
    user_states[user_id] = 0
    user_answers[user_id] = []

    await msg.answer("Assalomu alaykum! 👋 Siz bilan qisqa intervyu o‘tkazamiz.")
    await msg.answer(questions[0])  # birinchi savol


@dp.message()
async def interview_handler(msg: Message):
    user_id = msg.from_user.id

    # Agar user start bosmagan bo‘lsa
    if user_id not in user_states:
        await msg.answer("Iltimos /start buyrug‘ini yuboring!")
        return

    # Javobni saqlash
    current_index = user_states[user_id]
    user_answers[user_id].append(msg.text)

    # Keyingi savol
    if current_index + 1 < len(questions):
        user_states[user_id] += 1
        await msg.answer(questions[user_states[user_id]])
    else:
        # Intervyu tugadi
        await msg.answer("✅ Intervyu tugadi! Javoblaringiz uchun rahmat.")
        await msg.answer("📋 Sizning javoblaringiz:\n" + "\n".join(user_answers[user_id]))

        # Tozalash
        del user_states[user_id]
        del user_answers[user_id]


# Ishga tushirish
async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
