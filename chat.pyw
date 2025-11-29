import telebot
import requests

API_KEY = "4ce4d502663c00538387fd1d8f23ae96"
bot = telebot.TeleBot("8003583538:AAGZRbIjvdu1KXvT8n1Z6Vw6ArqY6zQ1r14")

@bot.message_handler(commands=['start'])
def start(message):
    # Відправляємо фото при старті
    photo = open("weather.jpg", "rb")
    bot.send_photo(
        message.chat.id,
        photo,
        caption="👋 Привіт! Я бот погоди."
    )

    # Додаємо текст окремим повідомленням
    bot.send_message(
        message.chat.id,
        "Введи місто, щоб дізнатися погоду!"
    )

@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ua"

    res = requests.get(url)

    if res.status_code == 200:
        data = res.json()
        temp = round(data['main']['temp'], 1)
        description = data['weather'][0]['description']

        # =====================
        # ВИБІР ФОТО ПО ТЕМПЕРАТУРІ
        # =====================
        if temp >= 20:
            photo = open("sunny.jpg", "rb")       # ☀️ тепла погода
        elif 5 <= temp < 20:
            photo = open("cloudy.jpg", "rb")      # ⛅ звичайна
        elif -10 <= temp < 5:
            photo = open("cold.jpg", "rb")        # ❄ прохолодна
        else:
            photo = open("frost.jpg", "rb")       # 🧊 мороз
        
        bot.send_photo(
            message.chat.id,
            photo,
            caption=f"📍 *{city}*\n🌡 Температура: *{temp}°C*\n☁️ {description}",
            parse_mode='Markdown'
        )

    else:
        bot.send_message(message.chat.id, "Не можу знайти таке місто 😔")

bot.polling(none_stop=True)
