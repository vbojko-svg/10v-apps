
import telebot
import os

from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Получаем токен
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN не найден в .env")

# Создаём бота
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Привет! Я Echo-бот 🤖\nОтправь мне сообщение, и я его повторю."
    )


@bot.message_handler(content_types=["text"])
def echo(message):
    bot.send_message(
        message.chat.id,
        message.text
    )


if __name__ == "__main__":
    print("Бот запущен!")
    bot.infinity_polling()
