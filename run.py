# run.py
from aiohttp import web
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import os

# Твой токен бота
BOT_TOKEN = "7284869970:AAF-hFGatWd3oFd36zrzKBGSfl0WyJQHfk0"

# Инициализация бота
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# Читаем HTML файл
with open('index.html', 'r', encoding='utf-8') as f:
    HTML_CONTENT = f.read()

# HTTP сервер для раздачи HTML
async def handle_html(request):
    return web.Response(
        text=HTML_CONTENT,
        content_type='text/html',
        headers={
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, POST',
            'Access-Control-Allow-Headers': 'Content-Type'
        }
    )

async def handle_root(request):
    return web.Response(
        text=HTML_CONTENT,
        content_type='text/html'
    )

# Хендлеры для бота с тёплыми сообщениями
@dp.message(Command("start"))
async def start_command(message: types.Message):
    web_app_url = "http://localhost:8080"
    
    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text="🎂 Открыть персональное поздравление",
                    web_app=WebAppInfo(url=web_app_url)
                )
            ]
        ]
    )
    
    await message.answer(
        f"💫 Привет! Это особенный бот создан специально для Зухры!\n\n"
        f"Зухра, спасибо тебе за всё! Ты невероятно творческий человек, который "
        f"постоянно создаёт что-то прекрасное своими руками...\n\n"
        f"А я вот могу выразить свою благодарность только так - "
        f"по-программистки, через код и технологии 💻\n\n"
        f"Нажми на кнопку ниже - там тебя ждёт сюрприз! 🎁",
        reply_markup=keyboard
    )

@dp.message(Command("zuhra"))
async def zuhra_command(message: types.Message):
    web_app_url = "http://localhost:8080"
    
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text="💝 Открыть моё поздравление", web_app=WebAppInfo(url=web_app_url))]
        ],
        resize_keyboard=True
    )
    
    await message.answer(
        "Зухра, дорогая! 🎀\n\n"
        "Ты всегда вдохновляла меня своим творчеством...\n"
        "Помнишь все те прекрасные вещи, что ты создавала своими руками? ✂️\n\n"
        "Ты дарила миру красоту через своё искусство, "
        "а я... я могу подарить тебе только это - "
        "частичку своей души, закодированную в нолики и единички...\n\n"
        "Это моя скромная попытка сказать тебе:\n"
        "💖 СПАСИБО, что ты есть!\n"
        "💖 СПАСИБО за твоё творчество!\n"
        "💖 СПАСИБО за каждый подаренный тобой момент!\n\n"
        "Нажми на кнопку ниже - я приготовил для тебя кое-что особенное! ✨",
        reply_markup=keyboard
    )

@dp.message(Command("thankyou"))
async def thankyou_command(message: types.Message):
    await message.answer(
        "Зухра... 🥺\n\n"
        "Знаешь, пока ты создавала свои шедевры руками, "
        "я наблюдал за тобой и думал: \"Вот она - настоящая магия!\" 🔮\n\n"
        "Ты превращала обычные материалы в нечто удивительное, "
        "вкладывая в каждую работу частичку своей души...\n\n"
        "А я... я мог только смотреть и восхищаться. "
        "И вот теперь, с помощью кода, я пытаюсь создать "
        "что-то столь же прекрасное, как твои творения...\n\n"
        "Это моё \"цифровое рукоделие\" для тебя! 💻✨"
    )

@dp.message(Command("creative"))
async def creative_command(message: types.Message):
    await message.answer(
        "🎨 ТВОРЧЕСТВО ЗУХРЫ 🎨\n\n"
        "Ты - воплощение творческой энергии! 💫\n"
        "Пока я писал код, ты создавала:\n\n"
        "✂️  Красивые поделки своими руками\n"
        "🎀  Уникальные украшения и аксессуары\n"
        "💐  Невероятные художественные работы\n"
        "✨  Магию из простых материалов\n\n"
        "И знаешь что? Твоё творчество вдохновляло меня "
        "создать эту программу! Каждая твоя работа - "
        "это как строка кода в программе под названием \"Красота\"! 🥰"
    )

@dp.message(Command("gift"))
async def gift_command(message: types.Message):
    web_app_url = "http://localhost:8080"
    
    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(text="🎁 Открыть мой подарок", web_app=WebAppInfo(url=web_app_url))]
        ]
    )
    
    await message.answer(
        "💝 Мой скромный подарок тебе, Зухра...\n\n"
        "Ты дарила мне столько прекрасных вещей, созданных твоими руками...\n"
        "А я могу подарить тебе только это - виртуальный мир, "
        "созданный моими руками... вернее, написанный ими на клавиатуре! ⌨️\n\n"
        "Это не сравнить с твоими настоящими, живыми творениями, "
        "но в эту программу я вложил столько же любви и заботы, "
        "сколько ты вкладываешь в свои работы! 💖\n\n"
        "Прими мой цифровой букет цветов! 🌸",
        reply_markup=keyboard
    )

# Обработка обычных сообщений
@dp.message()
async def handle_messages(message: types.Message):
    if any(word in message.text.lower() for word in ['спасибо', 'благодар', 'thanks']):
        await message.answer(
            "Нет, это Я должен сказать СПАСИБО тебе, Зухра! 🙏\n\n"
            "Спасибо за твоё творчество, за твою энергию, "
            "за то, что вдохновляешь меня становиться лучше! 💫\n\n"
            "Ты показываешь, что настоящая магия - это создавать "
            "красоту своими руками, а не только кодировать её! ✨"
        )
    elif any(word in message.text.lower() for word in ['творч', 'рукодел', 'поделк']):
        await message.answer(
            "🎨 О, твоё творчество! Это же нечто волшебное! 🔮\n\n"
            "Пока я сидел за компьютером, ты создавала реальную красоту...\n"
            "И знаешь? Каждая твоя работа вдохновляла меня "
            "сделать этот код чуть более красивым, чуть более душевным! 💖\n\n"
            "Ты - мой муза в мире программирования! ✨"
        )

async def start_http_server():
    """Запускаем HTTP сервер на порту 8080"""
    app = web.Application()
    
    app.router.add_get('/', handle_root)
    app.router.add_get('/index.html', handle_html)
    
    runner = web.AppRunner(app)
    await runner.setup()
    
    site = web.TCPSite(runner, 'localhost', 8080)
    await site.start()
    
    print("✅ HTTP сервер запущен на http://localhost:8080")

async def main():
    print("🚀 Запускаем бота с тёплыми сообщениями для Зухры...")
    
    http_task = asyncio.create_task(start_http_server())
    await asyncio.sleep(2)
    
    print("🤖 Запускаем телеграм бота...")
    print("💝 Бот готов передать твои тёплые слова Зухре!")
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("❌ Бот остановлен")