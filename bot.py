# таблица cats: id, breed, place
# команды: start, top, add, find
import sqlite3

from telebot import TeleBot

from config import *
from logic import DB_Manager

manager: DB_Manager
bot = TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start_command(message):
    bot.send_message(
        message.chat.id,
        """Привет! Я бот с базой данных о кошках!

        список команд:
        /top (число) -- показывает топ кошек из таблицы. по умолчанию топ 10,
        /add -- добавляет новую породу
        /find находит место породы в рейтинге
    """,
    )


@bot.message_handler(commands=["top"])
def top_command(message, manager):
    data = message.text.split()
    if len(data) > 1:
        cats = manager.top(int(data[1]))
    else:
        cats = manager.top()

    res = ""
    for cat in cats:
        res += cat[0] + "\n"

    bot.send_message(message.chat.id, res)


@bot.message_handler(commands=["add"])
def add_command(message, breed, place, manager):
    bot.send_message(message.chat.id, "введите название породы:")
    bot.register_next_step_handler(message, breed)


@bot.message_handler(commands=["find"])
def find_command(message, manager):
    data = message.text.split()
    if len(data) > 1:
        place = manager.find(data[1])
        if place:
            bot.send_message(message.chat.id, f"Место в рейтинге: {place}")
        else:
            bot.send_message(message.chat.id, "Такой породы нет")
    else:
        bot.send_message(
            message.chat.id, "Напиши породу после команды, например: /find Сиамская"
        )
