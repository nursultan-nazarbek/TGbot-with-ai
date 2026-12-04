import telebot
import requests
from telebot import types
import threading
import time

users = set()
bot = telebot.TeleBot('8595563497:AAHES5eFtQQjFiUZNh7irB7Gpv0AtqSfhKk')
nado = 2000
est = 0
vipil = 0
vrema = 100

@bot.message_handler(commands=['start'])
def send_welcome(message):
    users.add(message.chat.id)
    bot.send_message(
        message.chat.id,
        'Привет, я бот который будет напоминать вам пить воду'
    )

@bot.message_handler(commands=['status'])
def send_skolko_nado(message):
    bot.send_message(message.chat.id, f'Еще надо: {nado} мл')

@bot.message_handler(commands=['drank'])
def drank(message):
    global vipil, nado
    try:
        amount = int(message.text.split()[1])
        vipil += amount
        nado -= amount
        bot.send_message(message.chat.id, "Запомнил!")
    except (IndexError, ValueError):
        bot.send_message(message.chat.id, "Используйте: /drank 300")

@bot.message_handler(commands=['streminder'])
def set_reminder(message):
    global vrema

    try:
        vrema = int(message.text.split()[1])
        bot.send_message(
            message.chat.id,
            f"Теперь я буду напоминать каждые {vrema} ч."
        )
    except:
        bot.send_message(
            message.chat.id,
            "Используйте: /streminder 2"
        )

def reminder():
    while True:
        time.sleep(vrema * 3600)

        for user in users:
            bot.send_message(user, " Воды пей!")

threading.Thread(target=reminder, daemon=True).start()

bot.infinity_polling()