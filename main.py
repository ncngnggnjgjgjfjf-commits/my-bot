import telebot
from telebot import types

TOKEN = "9196063412:AAFcKH8c1T4Vjv2qo_DMOvcnKhhrbABOxFs"
bot = telebot.TeleBot(TOKEN)

def main_menu(chat_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("الهدايا 🎁", "حسابي 👤")
    markup.add("حول البوت ℹ️")
    bot.send_message(chat_id, "مرحباً بك في بوت جيفت الهدايا 🎁\nاختار من القائمة:", reply_markup=markup)

@bot.message_handler(commands=['start'])
def start(message):
    main_menu(message.chat.id)

@bot.message_handler(func=lambda message: True)
def reply(message):
    if message.text == "الهدايا 🎁":
        bot.reply_to(message, "لسه مفيش هدايا متاحة دلوقتي 🎁")
    elif message.text == "حسابي 👤":
        bot.reply_to(message, "ده حسابك: " + str(message.from_user.id))
    elif message.text == "حول البوت ℹ️":
        bot.reply_to(message, "ده بوت الهدايا بتاعنا 🎁")
    else:
        main_menu(message.chat.id)

print("BOT STARTED")
bot.infinity_polling()
