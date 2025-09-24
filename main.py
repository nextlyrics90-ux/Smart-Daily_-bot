import logging
from aiogram import Bot, Dispatcher, executor, types
import os

# Bot Token
API_TOKEN = os.getenv("8436486234:AAGbAHbsVnOejZuCxpXIKC_v-mH1aq_4HyQ")

# Logging
logging.basicConfig(level=logging.INFO)

# Init bot
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Start Command
@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.reply("👋 Welcome! আমি আপনার Smart Daily Assistant Bot 🚀\n\n"
                        "👉 /todo - টু-ডু লিস্ট ম্যানেজ করুন\n"
                        "👉 /habit - হ্যাবিট ট্র্যাক করুন\n"
                        "👉 /motivate - মোটিভেশন কোট পান\n"
                        "👉 /news - আজকের নিউজ\n"
                        "👉 /weather - আজকের আবহাওয়া")

# Motivation Command
@dp.message_handler(commands=['motivate'])
async def motivate(message: types.Message):
    quotes = [
        "🌟 Success doesn’t come to you, you go to it!",
        "💪 Discipline is the bridge between goals and accomplishment!",
        "🔥 Believe you can and you’re halfway there!"
    ]
    import random
    await message.reply(random.choice(quotes))

# Simple To-Do Example (Memory only)
user_todos = {}

@dp.message_handler(commands=['todo'])
async def todo(message: types.Message):
    user_id = message.from_user.id
    if user_id not in user_todos:
        user_todos[user_id] = []
    await message.reply("📝 আপনার টু-ডু লিস্টে কিছু যোগ করতে লিখুন: add কাজের নাম")

@dp.message_handler(lambda message: message.text.startswith("add "))
async def add_task(message: types.Message):
    user_id = message.from_user.id
    task = message.text[4:]
    if user_id not in user_todos:
        user_todos[user_id] = []
    user_todos[user_id].append(task)
    await message.reply(f"✅ কাজ যোগ করা হয়েছে: {task}")

@dp.message_handler(commands=['show'])
async def show_tasks(message: types.Message):
    user_id = message.from_user.id
    tasks = user_todos.get(user_id, [])
    if not tasks:
        await message.reply("❌ কোনো কাজ নেই")
    else:
        task_list = "\n".join([f"- {t}" for t in tasks])
        await message.reply(f"📝 আপনার কাজগুলো:\n{task_list}")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)