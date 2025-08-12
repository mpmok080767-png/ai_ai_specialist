#Первый код — бот-эхо

import telebot
from telebot import types
from request import gpt_request

def giga (message):
    bot.send_message(message.chat.id,gpt_request)


bot = telebot.TeleBot(open('api.txt').read()) # инициализация бота
btn1 = types.KeyboardButton('Расписание') # создание кнопки
btn2 = types.KeyboardButton('Домашнее задание') # создание кнопки
btn3 = types.KeyboardButton('Информация о школе') 
btn4 = types.KeyboardButton('Вопрос GigaChat') 
btn5 = types.KeyboardButton('ОБЩИЕ ВОПРОСЫ') 
markup = types.ReplyKeyboardMarkup(resize_keyboard=True)# сетка для кнопок
markup.add(btn1,btn2,btn3,btn4,btn5)

@bot.message_handler(commands=['start']) # определение реакции бота на /start
def send_wecome(message):# функции реакции на /start
    bot.reply_to(message, "Привет! Я учебный бот") # тело программы
    bot.send_message(message.chat.id, "Выберите действие:", 
                     reply_markup=markup)
    
  
@bot.message_handler(func=lambda message:True)
def handle_buttons(message):
    if message.text == 'Расписание':
        ph = open('расписание.jpg','rb')# путь к фото, тип чтения. rb-читать файл
        bot.send_photo(message.chat.id,ph,'Расписание')
        url = 'https://std-upload.storage.yandexcloud.net/iblock/16b/16b9a493c3bbecd4f84cdb0b81b29336/b39e0e03f574a593524a217df38ea080.jpg'
        bot.send_photo(message.chat.id,url,'Расписание')
#         bot.reply_to(message, "Сейчас лето, занятий нет.")
        
                
    elif message.text == 'Домашнее задание':
        doc = open('ЭТО ДОМАШНЕЕ ЗАДАНИЕ.pdf','rb')
        bot.send_document(message.chat.id, doc,caption='Домашнее задание',
                          visible_file_name='файл ДЗ.pdf')# отображение файла при получении у учащегося
        # bot.reply_to(message, "У вас каникулы, а всё ДЗ у учителей.")
        inline_markup = types.InlineKeyboardMarkup() #создание "шаблона" для инлайн копки
        btn = types.InlineKeyboardButton( #текст и ссылка для кнопки и её инициализация
            text="Летние активности",
            url="https://leto.mos.ru/"
        )
        inline_markup.add(btn) #добавление кнопки в "шаблон" для инлайн кнопок
        bot.send_message(message.chat.id, "Лучше посмотри летние активности", 
                         reply_markup=inline_markup) #отправка сообщения пользователю с кнопкой
        
        inline_markup.add(btn)
    elif message.text == "Информация о школе":
        school_site = "https://www.mos.ru/kultura/function/uchrezhdeniya/obrazovatelnye-organizacii/detskie-shkoly-iskusstv/dmsh-im-i-gaidna/"
        inline_markup = types.InlineKeyboardMarkup()
        inline_markup.add(types.InlineKeyboardButton("Перейти на сайт школы", url=school_site))
        bot.send_message(message.chat.id, "Официальный сайт школы:", reply_markup=inline_markup)
    
    elif message.text == "Успеваемость":
        bot.send_message(message.chat.id, "Как отдохнули?- 5")
    elif str(message.text).lower() == "привет":
        bot.reply_to(message,"Привет! помочь?")    
    elif message.text == 'Фото':
        try:
            ph = open('name_file.jpg','rb') #путь к фото, тип чтения. rb - читать файл
            bot.send_photo(message.chat.id,ph,'Ваше последнее фото')
        except BaseException:
            bot.reply_to(message, "Фото отсуствует, отправьте новое.")
    elif message.text == 'Вопрос GigaChat':
        msg = bot.reply_to(message, "Напиши текс запроса для языковой модели")
    bot.register_next_step_handler(msg,giga) 
     
 
@bot.message_handler(content_types=['photo'])   
def photoes(message):
      file_id = message.photo[-1].file_id # из полученного сообщения берем фото
      # ID хранится в последнем элементе с помощью обращения к нему мы получаем file id
      file_info = bot.get_file(file_id)# получение информации о самом файле по его ID
      download_file = bot.download_file(file_info.file_path) # загрузка файла в оперативную память
      with open('name_file.jpg','wb') as new_f: #сохранение файла
          new_f.write(download_file)
      bot.reply_to(message,'фото сохранено')# отправка уведомления пользователю
      
bot.polling()# отправка "настроек" в бот и его активация. Без него бот не запустится