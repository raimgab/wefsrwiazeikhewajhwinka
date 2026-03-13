import telebot
import random

bot = telebot.TeleBot('8122530905:AAHGeg-V29pc8lziHoxoa61kip2sSZHWZ7o')

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "привет")

@bot.message_handler(commands=['random'])
def random_chislo(m):
    n = random.randint(1, 100)
    bot.send_message(m.chat.id, "Ваше число: " + str(n))

@bot.message_handler(commands=['dice'])
def dice(m):
    d = random.randint(1, 6)
    bot.send_message(m.chat.id, "Выпало: " + str(d))

bot.polling(none_stop=True)