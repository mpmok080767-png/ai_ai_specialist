#Система автоматической оценки учебных эссе с использованием ML и NLP
#Предобработка текста

import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer, WordNetLemmatizer
from pymorphy2 import MorphAnalyzer  # Для русского языка

nltk.download('stopwords')
nltk.download('wordnet')

def preprocess_text(text, lang='russian'):
    # 1. Нормализация
    text = re.sub(r'[^\w\s]', '', text.lower())
    
    # 2. Токенизация
    tokens = text.split()
    
    # 3. Удаление стоп-слов
    stop_words = set(stopwords.words(lang))
    tokens = [t for t in tokens if t not in stop_words]
    
    # 4. Стемминг/Лемматизация
    if lang == 'russian':
        morph = MorphAnalyzer()
        tokens = [morph.parse(t)[0].normal_form for t in tokens]
    else:  # Для английского
        lemmatizer = WordNetLemmatizer()
        tokens = [lemmatizer.lemmatize(t) for t in tokens]
    
    return " ".join(tokens)

# Пример использования
processed_text = preprocess_text("Автоматизация оценки работ – важный шаг в образовании!")
print(processed_text)  # "автоматизация оценка работа важный шаг образование"