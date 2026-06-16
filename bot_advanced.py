import telebot
import os

TOKEN = os.environ.get('TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً فيك! أنا بوتك شغال على Render 🚀\nاكتب /start عشان تتأكد")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"انت قلت: {message.text}")
import os

TOKEN = os.environ.get('TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً فيك! أنا بوتك شغال على Render 🚀\nاكتب /start عشان تتأكد")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"انت قلت: {message.text}")
