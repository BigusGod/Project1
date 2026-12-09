import random
import telebot
bot = telebot.TeleBot("8630805925:AAGlavv3HBOzV1CLbOd1DRpKno-mVn5GnT4")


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
    else:
        bot.send_message(message.chat.id, "Такой категории нет!")
        return

    with open(file_name) as file:
        facts = file.read().split("\n\n")

    fact = random.choice(facts)

    bot.send_message(message.chat.id, fact)
bot.polling()
