import random
import telebot
bot = telebot.TeleBot("")


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Я EcoBot.\n"
        "Напиши одну из категорий:\n"
        "Мусор\n"
        "Глобальное потепление"
    )


@bot.message_handler(content_types=["text"])
def facts(message):
    if message.text == "Мусор":
        file_name = "facts/trash.txt"
    elif message.text == "Глобальное потепление":
        file_name = "facts/climate.txt"
    elif message.text == "Вода":
        file_name = "facts/water.txt"
    elif message.text == "Леса":
        file_name = "facts/forests.txt"
    elif message.text == "Животные":
        file_name = "facts/animals.txt"
    elif message.text == "Энергия":
        file_name = "facts/energy.txt"
    else:
        bot.send_message(message.chat.id, "Такой категории нет!")
        return
    #Без этой фигни бот выдавал что-то очень страшное
    with open(file_name, "r", encoding="utf-8") as file:
        facts = file.read().split("\n\n")

    fact = random.choice(facts)

    bot.send_message(message.chat.id, fact)
bot.polling()
