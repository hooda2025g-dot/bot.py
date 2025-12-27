
import telebot
from bot import echo_ai, get_user_data, update_user_data, get_ydl_options, get_main_keyboard, get_change_language_button, get_group_welcome_keyboard
import yt_dlp
import os

TOKEN = "8045022388:AAGbpVIOQ2K--uo_K9uYyx2i3JX1akZBVEg"
bot = telebot.TeleBot(TOKEN, parse_mode='HTML')

# استقبال أمر /start
@bot.message_handler(commands=['start'])
def start_handler(message):
    user = get_user_data(message.from_user.id)
    lang = user.get('language', None)
    if not lang:
        # أول مرة: اسأل عن اللغة
        bot.send_message(message.chat.id, "اختر لغتك / Choose your language:", reply_markup=get_change_language_button())
    else:
        welcome = echo_ai.get_welcome(lang)
        bot.send_message(message.chat.id, welcome, reply_markup=get_main_keyboard(lang, is_group=message.chat.type in ['group', 'supergroup']))

# استقبال ضغط زر تغيير اللغة
@bot.callback_query_handler(func=lambda call: call.data in ['lang_ar', 'lang_en', 'change_lang'])
def language_callback(call):
    if call.data == 'change_lang':
        bot.edit_message_text("اختر لغتك / Choose your language:", call.message.chat.id, call.message.message_id, reply_markup=get_change_language_button())
        return
    lang = 'ar' if call.data == 'lang_ar' else 'en'
    update_user_data(call.from_user.id, 'language', lang)
    welcome = echo_ai.get_welcome(lang)
    bot.edit_message_text(welcome, call.message.chat.id, call.message.message_id, reply_markup=get_main_keyboard(lang, is_group=call.message.chat.type in ['group', 'supergroup']))

# استقبال أي رسالة نصية (رابط أو سؤال)
@bot.message_handler(func=lambda m: True, content_types=['text'])
def text_handler(message):
    user = get_user_data(message.from_user.id)
    lang = user.get('language', 'ar')
    text = message.text.strip()
    # إذا كان نص فيه رابط
    if text.startswith('http'):
        bot.send_message(
            message.chat.id,
            '⏳ جاري التحميل...'
            ,reply_markup=get_main_keyboard(lang, is_group=message.chat.type in ['group', 'supergroup'])
        )
        try:
            opts = get_ydl_options('best', text)
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(text, download=True)
                file_path = ydl.prepare_filename(info)
            with open(file_path, 'rb') as f:
                bot.send_document(
                    message.chat.id, f,
                    reply_markup=get_main_keyboard(lang, is_group=message.chat.type in ['group', 'supergroup'])
                )
            os.remove(file_path)
        except Exception as e:
            bot.send_message(
                message.chat.id,
                f'❌ حدث خطأ أثناء التحميل: {e}',
                reply_markup=get_main_keyboard(lang, is_group=message.chat.type in ['group', 'supergroup'])
            )
    else:
        # رد ذكي على أي سؤال
        reply = echo_ai.smart_reply(text, lang)
        bot.send_message(message.chat.id, reply, reply_markup=get_main_keyboard(lang, is_group=message.chat.type in ['group', 'supergroup']))

# عند إضافة البوت لمجموعة، أرسل كيبورد ترحيب المجموعة
@bot.my_chat_member_handler()
def on_added_to_group(message):
    if message.new_chat_member.user.id == bot.get_me().id and message.new_chat_member.status in ['member', 'administrator']:
        lang = 'ar'
        bot.send_message(message.chat.id, "👋 تم إضافة البوت للمجموعة!", reply_markup=get_group_welcome_keyboard(lang))

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
