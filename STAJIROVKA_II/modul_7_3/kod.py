msg = bot.send_message(user_id,f'Продолжить? Ваши очки - {user_data[user_id]['score_math']}'
                           f', ваш уровень - {user_data[user_id]['level_math']}')

if corr == answ:
        user_data[user_id]['score_math'] += 1
        if user_data[user_id]['score_math'] >= 5:
            user_data[user_id]['level_math'] += 1
            save_user_data(user_data)
        bot.send_message(user_id, 'Правильно!')
        msg = bot.send_message(user_id, f'Продолжить? Ваши очки - {user_data[user_id]['score_math']}, ваш уровень -  {user_data[user_id]['level_math']}')
        
        
        
        elif message.text == "Начать обучение":
        user_data = load_user_data()
        user_id = str(message.from_user.id)
        level = user_data[user_id]['level']
        
        
        55555
        
        @bot.callback_query_handler(func=lambda call: call.data.startswith("answer_"))
def handle_answer(message):
    _,ques,answ,corr = message.data.split('_')
    user_id = str(message.from_user.id)
    bot.edit_message_text(
        chat_id=user_id,
        message_id=user_progres[user_id][2],
        text=f'{ques} \nНомер ответа - {int(answ)+1}',
        reply_markup=None
    )
    user_progres[user_id][0]+=1
    if int(answ) == int(corr):
        user_progres[user_id][1]+=1
    if user_progres[user_id][0] != len(questions):
        bot.send_message(user_id, 'Следующий вопрос')
        send_question(message, questions[user_progres[user_id][0]])
    else:
        bot.send_message(user_id, 'Тест завершён!')
        bot.send_message(user_id, f'Ты правильно ответил на {user_progres[user_id][1]}'
                         f' из {len(questions)} вопросов')
        user_data = load_user_data()
        score = round(user_progres[user_id][1]*100/len(questions),2)
        if score >= 60:
            user_data[user_id]['level']+=1
            bot.send_message(user_id, 'Вы прошли тест по этому модулю')
        else:
            bot.send_message(user_id, 'Вы не прошли тест, попробуйте снова')
        save_user_data(user_data)
        show_menu(message)
        