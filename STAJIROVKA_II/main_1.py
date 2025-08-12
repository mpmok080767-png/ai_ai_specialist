import telebot
from telebot import types
bot = telebot.TeleBot(open('api.txt').read()) #Инициализация бота

btn1 = types.KeyboardButton('Раписание') #создани   е кнопки
btn2 = types.KeyboardButton('ДЗ')
markup = types.ReplyKeyboardMarkup(resize_keyboard=True)#сетка для кнопок
markup.add(btn1,btn2)

@bot.message_handler(commands=['start']) #определение реакции бота на /start
def send_wecome(message): #функци реакции на /start
    bot.reply_to(message, "Привет! Я учебный бот") #тело программы
    bot.send_message(message.chat.id, "Выберите действие:", 
                     reply_markup=markup)
bot.polling() #отправка "настроек" в бот и его активация. 
# Без него бот неактивен 
