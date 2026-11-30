
import telebot
import os

from dotenv import load_dotenv
from telebot import types

# Завантажуємо змінні оточення
load_dotenv()

# Отримуємо токен
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN не знайдено в .env")

# Створюємо бота
bot = telebot.TeleBot(TOKEN)


# Створення Inline-кнопки меню
def create_start_keyboard():
    markup = types.InlineKeyboardMarkup()

    btn_menu = types.InlineKeyboardButton(
        "📋 Меню",
        callback_data="menu"
    )

    markup.add(btn_menu)
    return markup


# Створення Inline-меню
def create_menu_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=2)

    btn_start = types.InlineKeyboardButton(
        "🚀 Старт",
        callback_data="start"
    )

    btn_menu = types.InlineKeyboardButton(
        "📋 Меню",
        callback_data="menu"
    )

    markup.add(btn_start, btn_menu)
    return markup


# Команда /start
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привіт! Я Echo-бот 🤖\n"
        "Надішли мені повідомлення, і я його повторю.",
        reply_markup=create_start_keyboard()
    )


# Команда /menu
@bot.message_handler(commands=["menu"])
def menu(message):
    bot.send_message(
        message.chat.id,
        "📋 Обери потрібну дію:",
        reply_markup=create_menu_keyboard()
    )


# Обробка натискання Inline-кнопок
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

    if call.data == "start":
        bot.answer_callback_query(call.id)

        bot.send_message(
            call.message.chat.id,
            "Привіт! Я Echo-бот 🤖\n"
            "Надішли мені повідомлення, і я його повторю.",
            reply_markup=create_start_keyboard()
        )

    elif call.data == "menu":
        bot.answer_callback_query(call.id)

        bot.send_message(
            call.message.chat.id,
            "📋 Обери потрібну дію:",
            reply_markup=create_menu_keyboard()
        )


# Echo — повторення повідомлень
@bot.message_handler(content_types=["text"])
def echo(message):
    bot.send_message(
        message.chat.id,
        message.text
    )


if __name__ == "__main__":
    print("Бот запущено!")
    bot.infinity_polling()
