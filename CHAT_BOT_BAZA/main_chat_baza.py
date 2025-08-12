import json
import telebot
from telebot import types
from fuzzywuzzy import process, fuzz

# Загрузка базы знаний
def load_knowledge_base(file_path: str) -> dict:
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

# Поиск лучшего соответствия
def find_best_match(question: str, knowledge: dict) -> tuple:
    all_questions = []
    for category in knowledge.values():
        for qa in category:
            all_questions.append(qa['question'])
    
    best_match, score = process.extractOne(
        question, 
        all_questions, 
        scorer=fuzz.token_set_ratio
    )
    
    return best_match, score

# Получение ответа
def get_answer(question: str, knowledge: dict) -> str:
    best_match, score = find_best_match(question, knowledge)
    
    if score < 50:  # Порог соответствия
        return "Извините, я не нашел ответ на ваш вопрос. Попробуйте переформулировать."
    
    for category in knowledge.values():
        for qa in category:
            if qa['question'] == best_match:
                return qa['answer']
    
    return "Ответ не найден в базе знаний."

# Инициализация бота
TOKEN = "ВАШ_ТОКЕН_БОТА"
bot = telebot.TeleBot(TOKEN)
knowledge_base = load_knowledge_base("knowledge_base.json")

# Обработка команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    buttons = [
        types.KeyboardButton("Занятие 1"),
        types.KeyboardButton("Занятие 2"),
        types.KeyboardButton("Занятие 3"),
        types.KeyboardButton("Занятие 4"),
        types.KeyboardButton("Занятие 5"),
        types.KeyboardButton("Общие вопросы")
    ]
    markup.add(*buttons)
    
    bot.send_message(
        message.chat.id,
        "👋 Привет! Я бот-помощник по курсу Python. Выберите тему занятия:",
        reply_markup=markup
    )

# Показать вопросы по теме
@bot.message_handler(func=lambda msg: msg.text in knowledge_base)
def show_questions(message):
    topic = message.text
    questions = [qa["question"] for qa in knowledge_base[topic]]
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for question in questions:
        markup.add(types.KeyboardButton(question))
    markup.add(types.KeyboardButton("Назад"))
    
    bot.send_message(
        message.chat.id,
        f"📚 Вопросы по теме '{topic}':",
        reply_markup=markup
    )

# Обработка кнопки "Назад"
@bot.message_handler(func=lambda msg: msg.text == "Назад")
def go_back(message):
    send_welcome(message)

# Обработка вопросов
@bot.message_handler(func=lambda msg: True)
def handle_question(message):
    response = get_answer(message.text, knowledge_base)
    bot.send_message(message.chat.id, response)

if __name__ == "__main__":
    print("Бот запущен и готов отвечать на вопросы!")
    bot.infinity_polling()