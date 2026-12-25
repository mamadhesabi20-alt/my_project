import telebot
import base2
import rqu_ap
result = ''

bot = telebot.TeleBot(base2.TOKEN)
print("bot created...")

@bot.message_handler(commands=["start"])
def say_hello(message):
    bot.send_message(message.chat.id, text=" به ربات مووی تایم خوش آمدید")
    show_menu(message)

@bot.message_handler(commands=["menu"])
def show_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup(row_width=1)
    btn1 = telebot.types.KeyboardButton(text="ارتباط با ما...")
    btn2 = telebot.types.KeyboardButton(text="جستجوی فیلم❔")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text="انتخاب کنید:",
                    reply_markup=markup)

@bot.message_handler(commands=["find"])
def show_movie_info(message):
    movie_name = bot.send_message(message.chat.id, text="نام فیلم را وارد کنید:")
    global result
    result = rqu_ap.get_movie_information(movie_name)
    markup = telebot.types.InlineKeyboardMarkup()
    btn1 = telebot.types.InlineKeyboardButton(text="اطلاعات فیلم", callback_data="data")
    btn2 = telebot.types.InlineKeyboardButton(text="عکس فیلم", callback_data="posters")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text="گزینه مورد نظر را انتخاب کنید :", reply_markup=markup)


@bot.callback_query_handler(func= lambda call:True)
def call_answer(call):
    call_id = call.message.chat.id

    if call.data == "data":
        bot.send_message(call_id,
        text=f"{result["name"]}/n{result["year"]}/n{result["country"]}/n{result["imdb_rate"]}")
    
    elif call.data == "posters":
        bot.send_photo(call_id, photo=result["posters"])


@bot.message_handler(commands=["us"])
def us(message):
    with open("./media/ertebat.pdf","rb") as pdf_file:
            bot.send_document(message.chat.id,
                            document=pdf_file,
                            caption="اطلاعات ارتباطی با تیم ما")


@bot.message_handler(func=lambda message : True)
def response_menu(message):
    if message.text == "ارتباط با ما...":
        us(message)
    elif message.text == "ایمیل ما💬":
        email = "support@info.com"
        bot.send_message(message.chat.id, text=email)
    elif message.text == "تماس با ما📞":
        mobile = "02135567"
        bot.send_message(message.chat.id, text=mobile)
    elif message.text == "بازگشت❌":
        show_menu(message)
    elif message.text == "جستجوی فیلم❔":
        show_movie_info(message)





        
if __name__ == "__main__":
    bot.infinity_polling()