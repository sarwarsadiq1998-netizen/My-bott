import telebot
import yt_dlp
import os

# التوكن الخاص بك
API_TOKEN = '8752631296:AAGW8mIhPtVeiXmeNNd1677x4ZUKnP3_SMs'
bot = telebot.TeleBot(API_TOKEN)

# معرف قناتك
CHANNEL_ID = '@kurdxoinmakers' 

def check_sub(user_id):
    try:
        status = bot.get_chat_member(CHANNEL_ID, user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return True

def multi_zakhrafa(text):
    eng_chars = {'a': 'α', 'b': 'в', 'c': '¢', 'd': '∂', 'e': 'є', 'f': 'ƒ', 'g': 'g', 'h': 'н', 'i': 'ι', 'j': 'נ', 'k': 'к', 'l': 'ℓ', 'm': 'м', 'n': 'η', 'o': 'σ', 'p': 'ρ', 'q': 'ף', 'r': 'я', 's': 'ѕ', 't': 'т', 'u': 'υ', 'v': 'ν', 'w': 'ω', 'x': 'χ', 'y': 'у', 'z': 'z'}
    z_text = "".join(eng_chars.get(c.lower(), c) for c in text)
    return f"👑 亗 {text} 亗 👑\n\n✨ ☬ {z_text} ☬ ✨\n\n⚔️ 『 {text} 』 ⚔️\n\n🔱 ⫷ {z_text} ⫸ 🔱"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "✨ أهلاً بك في البوت! ✨\n\n📢 القناة: @kurdxoinmakers")

@bot.message_handler(func=lambda message: True)
def handle_all(message):
    txt = message.text
    if "tiktok.com" in txt or "instagram.com" in txt:
        msg = bot.reply_to(message, "جاري التحميل.. ⏳")
        opts = {'format': 'best', 'outtmpl': f'%(id)s.%(ext)s', 'quiet': True}
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(txt, download=True)
                path = ydl.prepare_filename(info)
            with open(path, 'rb') as v:
                bot.send_video(message.chat.id, v, caption="✨ @kurdxoinmakers")
            os.remove(path)
            bot.delete_message(message.chat.id, msg.message_id)
        except:
            bot.reply_to(message, "❌ حدث خطأ في التحميل.")
    else:
        bot.reply_to(message, f"✅ **الزخرفة:**\n\n{multi_zakhrafa(txt)}")

# تشغيل البوت
if __name__ == "__main__":
    bot.infinity_polling()
