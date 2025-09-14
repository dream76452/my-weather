import telebot
import requests
import json

#file = 'users.txt'
with open('tocen.txt') as f:
    tocen=f.read().strip()
with open('api.txt') as f:
    API=f.read().strip()


bot = telebot.TeleBot(tocen)
sunny_l = open("sunny_l.png",'rb')
cloud_l = open('cloud_l.png','rb')
cloudy_l = open('cloudy_l.png','rb')
sunny_d = open("sunny_d.png",'rb')
cloud_d = open('cloud_d.png','rb')
cloudy_d = open('cloudy_d.png','rb')


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,"Hello this is weather bot\nType name of city")
    user = message.from_user.username

    # with open(file) as f:
    #     text = f.read()
    #     if user not in text:
    #         with open(file,'a') as f:
    #             f.write(f'{user}\n')
            

    
# you dont can send image or voice
@bot.message_handler(content_types=['text'])
def get_weather(message):
    
    city = message.text.strip().lower()
    try:
        res = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric")
    
        
    
        data = json.loads(res.text)
    
        bot.reply_to(message,f'temp: {data['main']['temp']}')
    except KeyError:
        bot.send_message(message.chat.id,"City not found")
    else:
        

    
        sunrise = data['sys']['sunrise']
        sunset = data['sys']['sunset']
        now_time = data['dt']
        if now_time > sunset:
            if data['clouds']['all'] < 15:
                bot.send_photo(message.chat.id,sunny_d)
            if data['clouds']['all'] > 15 and data['clouds']['all'] < 90:
                bot.send_photo(message.chat.id,cloudy_d)
            if data['clouds']['all'] >= 90:
                bot.send_photo(message.chat.id,cloud_d)
        if now_time < sunset and now_time > sunrise:
            if data['clouds']['all'] < 15:
                bot.send_photo(message.chat.id,sunny_l)
            if data['clouds']['all'] > 15 and data['clouds']['all'] < 90:
                bot.send_photo(message.chat.id,cloudy_l)
            if data['clouds']['all'] >= 90:
                bot.send_photo(message.chat.id,cloud_l)
    
bot.infinity_polling()