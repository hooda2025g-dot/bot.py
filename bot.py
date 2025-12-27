import telebot
import os
import yt_dlp
import json
import re
import time
import random
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime

TOKEN = "8045022388:AAGbpVIOQ2K--uo_K9uYyx2i3JX1akZBVEg"
FFMPEG_PATH = 'C:/ffmpeg/bin/ffmpeg.exe'

bot = telebot.TeleBot(TOKEN, parse_mode='HTML')
USER_DATA_FILE = 'users_data.json'

STATS_CHAT_ID = "hooda_227"
temp_data = {}

# ========== نظام الذكاء الاصطناعي الذكي والودود ==========

class ECHO_AI_Assistant:
    """مساعد ذكي وودود يفهم أي سؤال ويرد ردود عملية"""
    
    def __init__(self):
        self.bot_name = "بوت ايكو"
        self.channel = "@ECHOPRO1"
        
        # قاعدة معرفة ذكية مع ردود عملية
        self.smart_responses = {
            # أسئلة عن القناة والروابط
            "قناة": {
                "ar": [
                    "📢 <b>قناتنا الرسمية:</b> @ECHOPRO1\n\n"
                    "انضم علشان تكون أول من يشوف التحديثات الجديدة! 👑",
                    
                    "🎯 <b>تابعنا على:</b> @ECHOPRO1\n\n"
                    "هتلاقي كل جديد عن البوت وأخر الأخبار هناك! 🔥",
                    
                    "✨ <b>القناة:</b> @ECHOPRO1\n\n"
                    "انضم دلوقتي عشان متتأخرش على أي تحديث! 🚀"
                ],
                "en": [
                    "📢 <b>Our official channel:</b> @ECHOPRO1\n\n"
                    "Join to be first to see new updates! 👑",
                    
                    "🎯 <b>Follow us on:</b> @ECHOPRO1\n\n"
                    "You'll find all bot news and updates there! 🔥",
                    
                    "✨ <b>Channel:</b> @ECHOPRO1\n\n"
                    "Join now so you don't miss any update! 🚀"
                ]
            },
            
            # كيفية التحميل
            "تحميل": {
                "ar": [
                    "🎬 <b>طريقة التحميل السهلة:</b>\n\n"
                    "1. أرسل رابط الفيديو 🔗\n"
                    "2. اختار الجودة المناسبة 🎯\n"
                    "3. استلم الفيديو خلال ثواني ⚡\n\n"
                    "ومبروك عليك الفيديو! 👏🏻",
                    
                    "🚀 <b>كيف تحمل بسرعة:</b>\n\n"
                    "• نسخ الرابط من أي منصة\n"
                    "• لصق الرابط هنا\n"
                    "• اختيار الجودة\n"
                    "• الانتظار شوية 🤏\n"
                    "• الفيديو هيجيلك جاهز! 🎉",
                    
                    "💡 <b>الطريقة:</b>\n\n"
                    "أرسل الرابط ← اختار الجودة ← استلم الفيديو\n\n"
                    "سهلة صح؟ 😎"
                ],
                "en": [
                    "🎬 <b>Easy download method:</b>\n\n"
                    "1. Send video link 🔗\n"
                    "2. Choose suitable quality 🎯\n"
                    "3. Receive video in seconds ⚡\n\n"
                    "Congratulations on your video! 👏🏻",
                    
                    "🚀 <b>How to download fast:</b>\n\n"
                    "• Copy link from any platform\n"
                    "• Paste link here\n"
                    "• Choose quality\n"
                    "• Wait a bit 🤏\n"
                    "• Video will be ready! 🎉",
                    
                    "💡 <b>The method:</b>\n\n"
                    "Send link ← Choose quality ← Get video\n\n"
                    "Easy, right? 😎"
                ]
            },
            
            # الجودة
            "جودة": {
                "ar": [
                    "🎯 <b>خيارات الجودة:</b>\n\n"
                    "📺 <b>فيديو:</b>\n"
                    "• 144p (أصغر حجم)\n"
                    "• 240p\n"
                    "• 360p (متوسط)\n"
                    "• 480p (جيد)\n"
                    "• 720p (HD)\n"
                    "• 1080p (Full HD)\n"
                    "• 2160p (4K)\n"
                    "• أفضل جودة 🔥\n\n"
                    "🎵 <b>صوت:</b>\n"
                    "• صوت فقط (192kbps)",
                    
                    "⚡ <b>نصيحة الجودة:</b>\n\n"
                    "• للسرعة: 480p أو 360p\n"
                    "• للجودة: 720p أو 1080p\n"
                    "• للصوت: اختار 'صوت فقط'\n"
                    "• للأفضل: 'أفضل جودة'",
                    
                    "💎 <b>اختر المناسب لك:</b>\n\n"
                    "◽ سرعة → جودة أقل\n"
                    "◽ جودة → سرعة أقل\n"
                    "◽ توازن → 720p"
                ],
                "en": [
                    "🎯 <b>Quality options:</b>\n\n"
                    "📺 <b>Video:</b>\n"
                    "• 144p (smallest size)\n"
                    "• 240p\n"
                    "• 360p (medium)\n"
                    "• 480p (good)\n"
                    "• 720p (HD)\n"
                    "• 1080p (Full HD)\n"
                    "• 2160p (4K)\n"
                    "• Best quality 🔥\n\n"
                    "🎵 <b>Audio:</b>\n"
                    "• Audio only (192kbps)",
                    
                    "⚡ <b>Quality tip:</b>\n\n"
                    "• For speed: 480p or 360p\n"
                    "• For quality: 720p or 1080p\n"
                    "• For audio: choose 'Audio only'\n"
                    "• For best: 'Best quality'",
                    
                    "💎 <b>Choose what suits you:</b>\n\n"
                    "◽ Speed → Lower quality\n"
                    "◽ Quality → Lower speed\n"
                    "◽ Balance → 720p"
                ]
            },
            
            # المنصات
            "منصات": {
                "ar": [
                    "📱 <b>المنصات اللي بنشتغل معاها:</b>\n\n"
                    "✅ يوتيوب - YouTube\n"
                    "✅ تيك توك - TikTok\n"
                    "✅ انستجرام - Instagram\n"
                    "✅ فيسبوك - Facebook\n"
                    "✅ تويتر - Twitter/X\n"
                    "✅ بنترست - Pinterest\n"
                    "✅ ريديت - Reddit\n"
                    "✅ سناب شات - Snapchat\n"
                    "✅ لايكي - Likee\n\n"
                    "وغيرهم كتير! 🌐",
                    
                    "🔗 <b>أي رابط من أي منصة:</b>\n\n"
                    "• لو عندك رابط فيديو\n"
                    "• أرسله هنا\n"
                    "• هنحاول نحمله لك\n\n"
                    "مافيش منصة مش بنشتغل معاها تقريبا! 😉",
                    
                    "🌍 <b>كل المنصات متاحة:</b>\n\n"
                    "جرب أي رابط وهنشوف 👀"
                ],
                "en": [
                    "📱 <b>Platforms we work with:</b>\n\n"
                    "✅ YouTube\n"
                    "✅ TikTok\n"
                    "✅ Instagram\n"
                    "✅ Facebook\n"
                    "✅ Twitter/X\n"
                    "✅ Pinterest\n"
                    "✅ Reddit\n"
                    "✅ Snapchat\n"
                    "✅ Likee\n\n"
                    "And many more! 🌐",
                    
                    "🔗 <b>Any link from any platform:</b>\n\n"
                    "• If you have video link\n"
                    "• Send it here\n"
                    "• We'll try to download it\n\n"
                    "Almost no platform we don't work with! 😉",
                    
                    "🌍 <b>All platforms available:</b>\n\n"
                    "Try any link and we'll see 👀"
                ]
            },
            
            # المشاكل والحلول
            "مشكلة": {
                "ar": [
                    "🔧 <b>لو في مشكلة:</b>\n\n"
                    "1. تأكد من صحة الرابط\n"
                    "2. جرب رابط تاني\n"
                    "3. اختار جودة أقل\n"
                    "4. أعد المحاولة\n\n"
                    "لو فضلت المشكلة:\nراسلنا @ECHOPRO1",
                    
                    "⚠️ <b>حلول سريعة:</b>\n\n"
                    "• الرابط مش شغال → جرب تاني\n"
                    "• التحميل بطيء → جودة أقل\n"
                    "• الفيديو مش بيجيلك → انتظر شوية\n"
                    "• أي مشكلة تانية → /start",
                    
                    "🛠️ <b>إصلاح المشاكل:</b>\n\n"
                    "في أغلب المشاكل:\nإعادة المحاولة بتصلحها! 🔄"
                ],
                "en": [
                    "🔧 <b>If there's a problem:</b>\n\n"
                    "1. Check link validity\n"
                    "2. Try another link\n"
                    "3. Choose lower quality\n"
                    "4. Try again\n\n"
                    "If problem continues:\nMessage us @ECHOPRO1",
                    
                    "⚠️ <b>Quick solutions:</b>\n\n"
                    "• Link not working → Try another\n"
                    "• Slow download → Lower quality\n"
                    "• Video not coming → Wait a bit\n"
                    "• Any other problem → /start",
                    
                    "🛠️ <b>Fixing problems:</b>\n\n"
                    "In most problems:\nTrying again fixes it! 🔄"
                ]
            },
            
            # المساعدة العامة
            "مساعدة": {
                "ar": [
                    "🆘 <b>كيف أساعدك؟</b>\n\n"
                    "• أرسل رابط فيديو عشان تحمله\n"
                    "• اسألني عن أي حاجة\n"
                    "• اختار من الأزرار تحت\n\n"
                    "أنا هنا علشانك! 😊",
                    
                    "💬 <b>عايز إيه؟</b>\n\n"
                    "• تحميل فيديو ← أرسل رابط\n"
                    "• تغيير لغة ← اضغط 🌐\n"
                    "• المساعدة ← اضغط 🆘\n"
                    "• القناة ← @ECHOPRO1",
                    
                    "🤝 <b>خدمني إزاي:</b>\n\n"
                    "1. أرسل رابط فيديو\n"
                    "2. أو اسأل سؤال\n"
                    "3. أو استخدم الأزرار\n\n"
                    "سهل وبسيط! ✨"
                ],
                "en": [
                    "🆘 <b>How can I help?</b>\n\n"
                    "• Send video link to download\n"
                    "• Ask me anything\n"
                    "• Choose from buttons below\n\n"
                    "I'm here for you! 😊",
                    
                    "💬 <b>What do you want?</b>\n\n"
                    "• Download video ← Send link\n"
                    "• Change language ← Press 🌐\n"
                    "• Help ← Press 🆘\n"
                    "• Channel ← @ECHOPRO1",
                    
                    "🤝 <b>How to use me:</b>\n\n"
                    "1. Send video link\n"
                    "2. Or ask question\n"
                    "3. Or use buttons\n\n"
                    "Easy and simple! ✨"
                ]
            },
            
            # التحية
            "مرحبا": {
                "ar": [
                    "مرحباً! 😊\n\n"
                    "أهلاً وسهلاً في بوت ايكو!\n\n"
                    "عايز تحمل فيديو؟\nأرسل الرابط دلوقتي! 🎬",
                    
                    "أهلاً بيك! 👋\n\n"
                    "سعيد إنك هنا!\n\n"
                    "جرب تحمل فيديو:\n1. أرسل رابط\n2. اختار جودة\n3. استلم الفيديو 🎉",
                    
                    "هاي! 🌟\n\n"
                    "مرحبة فيك!\n\n"
                    "جرب البوت:\nأرسل رابط واتفرج على السحر! ✨"
                ],
                "en": [
                    "Hello! 😊\n\n"
                    "Welcome to ECHO bot!\n\n"
                    "Want to download video?\nSend link now! 🎬",
                    
                    "Hi there! 👋\n\n"
                    "Happy you're here!\n\n"
                    "Try downloading video:\n1. Send link\n2. Choose quality\n3. Get video 🎉",
                    
                    "Hey! 🌟\n\n"
                    "Welcome!\n\n"
                    "Try the bot:\nSend link and watch the magic! ✨"
                ]
            },
            
            # الشكر
            "شكرا": {
                "ar": [
                    "العفو! 😊\n\n"
                    "سعيد إنني قدرت أساعدك!\n\n"
                    "لو محتاج أي حاجة تاني\nأنا هنا! 💪",
                    
                    "لا شكر على واجب! 🌹\n\n"
                    "ده واجبي علشانك!\n\n"
                    "جرب تحميل فيديو\nهتعجبك السرعة! ⚡",
                    
                    "شكراً ليك! 🙏\n\n"
                    "أنت الرائع!\n\n"
                    "شارك البوت مع أصحابك! 👥"
                ],
                "en": [
                    "You're welcome! 😊\n\n"
                    "Happy I could help you!\n\n"
                    "If you need anything else\nI'm here! 💪",
                    
                    "No problem! 🌹\n\n"
                    "It's my duty for you!\n\n"
                    "Try downloading video\nYou'll like the speed! ⚡",
                    
                    "Thank you! 🙏\n\n"
                    "You're awesome!\n\n"
                    "Share bot with friends! 👥"
                ]
            },
            
            # الأوامر
            "أوامر": {
                "ar": [
                    "⌨️ <b>الأوامر السهلة:</b>\n\n"
                    "/start - يفتح البوت\n"
                    "/help - المساعدة\n"
                    "/channel - القناة\n\n"
                    "بس الأزرار تحت أسهل! 😉",
                    
                    "🔘 <b>مافيش أوامر كتير:</b>\n\n"
                    "كل حاجة في الأزرار!\n\n"
                    "بس لو عايز:\n/start - البداية\n/help - المساعدة\n/channel - القناة",
                    
                    "✨ <b>الطريقة الأسهل:</b>\n\n"
                    "مافيش حاجة اسمها أوامر!\n\n"
                    "• أرسل رابط ← بيشتغل\n"
                    "• اضغط زر ← بيشتغل\n"
                    "• اسأل سؤال ← بيرد\n\n"
                    "سهلة! 😎"
                ],
                "en": [
                    "⌨️ <b>Easy commands:</b>\n\n"
                    "/start - Opens bot\n"
                    "/help - Help\n"
                    "/channel - Channel\n\n"
                    "But buttons below are easier! 😉",
                    
                    "🔘 <b>Not many commands:</b>\n\n"
                    "Everything in buttons!\n\n"
                    "But if you want:\n/start - Start\n/help - Help\n/channel - Channel",
                    
                    "✨ <b>Easiest way:</b>\n\n"
                    "No such thing as commands!\n\n"
                    "• Send link → Works\n"
                    "• Press button → Works\n"
                    "• Ask question → Replies\n\n"
                    "Easy! 😎"
                ]
            },
            
            # المجموعات
            "مجموعة": {
                "ar": [
                    "👥 <b>شغال في المجموعات!</b>\n\n"
                    "• أضف البوت لمجموعتك\n"
                    "• أرسل رابط في المجموعة\n"
                    "• البوت هيرد عليك هناك\n\n"
                    "سهل ومافيش تعقيد! ✅",
                    
                    "💬 <b>في القروبات:</b>\n\n"
                    "أرسل رابط فيديو في الجروب\nوهيجيبهولك في نفس الجروب!\n\n"
                    "مافيش داعي للخاص! 🚫",
                    
                    "📢 <b>إضافة للجروب:</b>\n\n"
                    "اضغط على زر 'أضفني لمجموعتك'\nواختار الجروب!\n\n"
                    "وهيرحب بالكل! 👋"
                ],
                "en": [
                    "👥 <b>Works in groups!</b>\n\n"
                    "• Add bot to your group\n"
                    "• Send link in group\n"
                    "• Bot will reply there\n\n"
                    "Easy and no complications! ✅",
                    
                    "💬 <b>In groups:</b>\n\n"
                    "Send video link in group\nAnd it will bring it in same group!\n\n"
                    "No need for private! 🚫",
                    
                    "📢 <b>Add to group:</b>\n\n"
                    "Press 'Add me to your group' button\nAnd choose group!\n\n"
                    "And it will welcome everyone! 👋"
                ]
            }
        }
        
        # الكلمات المفتاحية
        self.keywords = {
            "ar": {
                "قناة": ["قناة", "قنات", "شبكة", "تليجرام", "تليقرام", "channel", "@"],
                "تحميل": ["تحميل", "تحمل", "نزل", "نزلي", "download", "how", "كيف", "ازاي"],
                "جودة": ["جودة", "دقة", "quality", "كواليتي", "حجم", "quality"],
                "منصات": ["منصات", "مواقع", "تطبيقات", "انستجرام", "يوتيوب", "تيك", "tiktok"],
                "مشكلة": ["مشكلة", "غلط", "خطأ", "ما بينزل", "ما يشتغل", "error", "problem"],
                "مساعدة": ["مساعدة", "ساعد", "help", "دعم", "support"],
                "مرحبا": ["مرحبا", "اهلا", "هلا", "السلام", "هاي", "hi", "hello"],
                "شكرا": ["شكرا", "متشكر", "مشكور", "thanks", "thank"],
                "أوامر": ["أوامر", "commands", "ماذا اكتب", "اي امر"],
                "مجموعة": ["مجموعة", "جروب", "قروب", "group", "groups"]
            },
            "en": {
                "channel": ["channel", "@", "telegram", "link"],
                "download": ["download", "how to", "get video", "save video"],
                "quality": ["quality", "resolution", "size", "best quality"],
                "platforms": ["platforms", "sites", "youtube", "tiktok", "instagram"],
                "problem": ["problem", "error", "not working", "issue"],
                "help": ["help", "support", "assist", "how"],
                "hello": ["hi", "hello", "hey", "welcome"],
                "thanks": ["thanks", "thank you", "thx", "appreciate"],
                "commands": ["commands", "command", "what to type"],
                "group": ["group", "groups", "channel", "chat"]
            }
        }
    
    def smart_reply(self, query, language='ar'):
        """رد ذكي على أي سؤال"""
        query_lower = query.lower()
        
        # تحليل السؤال للغة
        if language == 'ar':
            keywords = self.keywords["ar"]
        else:
            keywords = self.keywords["en"]
        
        # البحث عن الموضوع المناسب
        for topic, words in keywords.items():
            for word in words:
                if word in query_lower:
                    # اختيار رد عشوائي من الموضوع
                    responses = self.smart_responses.get(topic, {}).get(language, [])
                    if responses:
                        return random.choice(responses)
        
        # إذا لم يتم العثور، رد عام ذكي
        return self.general_smart_reply(query, language)
    
    def general_smart_reply(self, query, language):
        """رد عام ذكي لأي سؤال"""
        query_lower = query.lower()
        
        # الكلمات العامة التي تشير إلى سؤال عن البوت
        bot_words_ar = ["بوت", "ايكو", "echo", "السؤال", "سؤال", "اعرف", "اسأل"]
        bot_words_en = ["bot", "echo", "question", "ask", "know", "tell"]
        
        # التحقق إذا كان السؤال عن البوت
        if language == 'ar':
            check_words = bot_words_ar
        else:
            check_words = bot_words_en
        
        for word in check_words:
            if word in query_lower:
                # سؤال عن البوت
                if language == 'ar':
                    responses = [
                        f"🎯 <b>بخصوص '{query}':</b>\n\n"
                        "أنا بوت ايكو لتحميل الفيديوهات!\n\n"
                        "🔹 <b>إزاي تشغلني:</b>\n"
                        "• أرسل رابط فيديو\n"
                        "• أو اسألني سؤال\n\n"
                        "🔹 <b>هقدر أساعدك في:</b>\n"
                        "• تحميل أي فيديو\n"
                        "• الإجابة على أسئلتك\n"
                        "• حل المشاكل\n\n"
                        "جرب تشارك معايا رابط! 😊",
                        
                        f"🤔 <b>سألت عن '{query}':</b>\n\n"
                        "ده سؤال حلو!\n\n"
                        "أنا هنا علشان:\n"
                        "• أحمل لك الفيديوهات\n"
                        "• أرد على استفساراتك\n"
                        "• أساعدك بأي طريقة\n\n"
                        "فكرت تجرب ترسل رابط فيديو؟ 🎬",
                        
                        f"💭 <b>'{query}'</b>\n\n"
                        "أنا بوت تحميل فيديوهات ذكي!\n\n"
                        "بسألك سؤال:\n"
                        "عندك رابط فيديو عايز تحمله؟\n\n"
                        "لو عندك، أرسله!\n"
                        "لو مش عندك، اسأل أي حاجة! 💬"
                    ]
                else:
                    responses = [
                        f"🎯 <b>Regarding '{query}':</b>\n\n"
                        "I'm ECHO bot for downloading videos!\n\n"
                        "🔹 <b>How to use me:</b>\n"
                        "• Send video link\n"
                        "• Or ask me a question\n\n"
                        "🔹 <b>I can help with:</b>\n"
                        "• Downloading any video\n"
                        "• Answering your questions\n"
                        "• Solving problems\n\n"
                        "Try sharing a link with me! 😊",
                        
                        f"🤔 <b>You asked about '{query}':</b>\n\n"
                        "That's a good question!\n\n"
                        "I'm here to:\n"
                        "• Download videos for you\n"
                        "• Answer your inquiries\n"
                        "• Help you any way\n\n"
                        "Thought about trying to send a video link? 🎬",
                        
                        f"💭 <b>'{query}'</b>\n\n"
                        "I'm a smart video download bot!\n\n"
                        "Let me ask you:\n"
                        "Do you have a video link to download?\n\n"
                        "If you do, send it!\n"
                        "If not, ask anything! 💬"
                    ]
                return random.choice(responses)
        
        # إذا كان سؤال عام
        if language == 'ar':
            responses = [
                "🧐 <b>سؤال مثير!</b>\n\n"
                "أنا بوت ايكو المتخصص في تحميل الفيديوهات!\n\n"
                "◽ لو عندك رابط فيديو ← أرسله\n"
                "◽ لو عايز تسأل عن البوت ← تفضل\n"
                "◽ لو محتاج مساعدة ← أنا هنا\n\n"
                "أيش رأيك نجرب تحميل فيديو؟ 😄",
                
                "🌟 <b>أهلاً بك!</b>\n\n"
                "أنا مساعدك الذكي لتحميل الفيديوهات!\n\n"
                "ممكن أساعدك:\n"
                "• في تحميل فيديو من أي منصة\n"
                "• في الإجابة على أسئلتك\n"
                "• في أي استفسار عن البوت\n\n"
                "عندك رابط فيديو؟ شاركه معايا! 🎥",
                
                "💡 <b>فكرة!</b>\n\n"
                "جرب تحميل فيديو معايا!\n\n"
                "الطريقة:\n"
                "1. خد رابط فيديو من أي مكان\n"
                "2. أرسله لي هنا\n"
                "3. اختار الجودة\n"
                "4. استلم الفيديو!\n\n"
                "سهلة وبسيطة! ✨"
            ]
        else:
            responses = [
                "🧐 <b>Interesting question!</b>\n\n"
                "I'm ECHO bot specialized in video downloading!\n\n"
                "◽ If you have video link ← Send it\n"
                "◽ If want to ask about bot ← Go ahead\n"
                "◽ If need help ← I'm here\n\n"
                "What about trying to download a video? 😄",
                
                "🌟 <b>Welcome!</b>\n\n"
                "I'm your smart assistant for video downloading!\n\n"
                "I can help you:\n"
                "• Download video from any platform\n"
                "• Answer your questions\n"
                "• Any inquiry about the bot\n\n"
                "Have a video link? Share it with me! 🎥",
                
                "💡 <b>Idea!</b>\n\n"
                "Try downloading video with me!\n\n"
                "The method:\n"
                "1. Take video link from anywhere\n"
                "2. Send it to me here\n"
                "3. Choose quality\n"
                "4. Get the video!\n\n"
                "Easy and simple! ✨"
            ]
        
        return random.choice(responses)
    
    def get_welcome(self, language):
        """رسالة ترحيب ذكية"""
        if language == 'ar':
            return (
                "🚀 <b>أهلاً بك في بوت ايكو الذكي!</b>\n\n"
                "أنا هنا علشان أحمل لك أي فيديو من أي منصة! 🌐\n\n"
                "✨ <b>الطريقة:</b>\n"
                "1. أرسل رابط الفيديو\n"
                "2. اختار الجودة\n"
                "3. استلم الفيديو جاهز!\n\n"
                "💬 <b>وكمان:</b>\n"
                "• اسألني أي سؤال\n"
                "• أنا هرد عليك\n"
                "• مافيش أسئلة صعبة!\n\n"
                "جرب دلوقتي! أرسل رابط أو اسأل سؤال 😊"
            )
        else:
            return (
                "🚀 <b>Welcome to ECHO Smart Bot!</b>\n\n"
                "I'm here to download any video from any platform for you! 🌐\n\n"
                "✨ <b>The method:</b>\n"
                "1. Send video link\n"
                "2. Choose quality\n"
                "3. Get video ready!\n\n"
                "💬 <b>And also:</b>\n"
                "• Ask me any question\n"
                "• I'll reply to you\n"
                "• No difficult questions!\n\n"
                "Try now! Send link or ask question 😊"
            )


# إنشاء المساعد الذكي
echo_ai = ECHO_AI_Assistant()


# ========== قاعدة بيانات المشاهير ==========
FAMOUS_CREATORS = {
    "ashrafmustafa": {
        "names": ["التقني أشرف مصطفي", "أشرف مصطفي", "Ashraf Mustafa", "Eltaqny Ashraf"],
        "channels": ["@ashrafmustafa", "@Eltaqny", "ashrafmustafa", "eltaqny"],
        "urls": [
            "youtube.com/@ashrafmustafa",
            "youtube.com/c/ashrafmustafa",
            "tiktok.com/@ashrafmustafa"
        ]
    },
    "mrbeast": {
        "names": ["مستر بيست", "MrBeast", "Jimmy Donaldson", "جيمي دونالدسون"],
        "channels": ["@MrBeast", "@MrBeastGaming", "mrbeast"],
        "urls": [
            "youtube.com/@MrBeast",
            "youtube.com/c/MrBeast",
            "tiktok.com/@mrbeast"
        ]
    }
}


def load_user_data():
    if os.path.exists(USER_DATA_FILE):
        try:
            with open(USER_DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}


def save_user_data(user_data):
    try:
        with open(USER_DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(user_data, f, ensure_ascii=False, indent=2)
    except:
        pass


def get_user_data(user_id):
    user_data = load_user_data()
    uid = str(user_id)

    if uid not in user_data:
        user_data[uid] = {
            'first_time': True,
            'language': 'ar',
            'join_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'download_count': 0,
            'last_active': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'default_quality': 'best',
            'name': f"User_{user_id}",
            'ai_interactions': 0
        }
        save_user_data(user_data)
        
        send_stats_to_admin(f"👤 <b>مستخدم جديد</b>\n\n🆔 {user_id}\n📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n🌐 عربي")

    return user_data[uid]


def update_user_data(user_id, key, value):
    user_data = load_user_data()
    uid = str(user_id)
    if uid not in user_data:
        get_user_data(user_id)
    user_data[uid][key] = value
    user_data[uid]['last_active'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_user_data(user_data)


def send_stats_to_admin(message):
    try:
        if STATS_CHAT_ID.startswith('@'):
            bot.send_message(STATS_CHAT_ID, message, parse_mode='HTML')
        else:
            bot.send_message(int(STATS_CHAT_ID), message, parse_mode='HTML')
    except:
        pass


def get_change_language_button():
    kb = InlineKeyboardMarkup()
    kb.row(
        InlineKeyboardButton("🇸🇦 العربية", callback_data='lang_ar'),
        InlineKeyboardButton("🇺🇸 English", callback_data='lang_en')
    )
    return kb


def get_main_keyboard(language, is_group=False):
    kb = InlineKeyboardMarkup(row_width=2)
    
    if language == 'ar':
        kb.add(
            InlineKeyboardButton("🌐 تغيير اللغة", callback_data='change_lang'),
            InlineKeyboardButton("🆘 المساعدة", callback_data='help_command'),
            InlineKeyboardButton("🤖 اسألني", callback_data='ai_assistant')
        )
        
        kb.add(InlineKeyboardButton("➕ أضفني لمجموعتك 📢", url=f"https://t.me/{bot.get_me().username}?startgroup=true"))
        
        kb.add(InlineKeyboardButton("📢 قناتنا @ECHOPRO1", url="https://t.me/ECHOPRO1"))
        
    else:
        kb.add(
            InlineKeyboardButton("🌐 Change Language", callback_data='change_lang'),
            InlineKeyboardButton("🆘 Help", callback_data='help_command'),
            InlineKeyboardButton("🤖 Ask Me", callback_data='ai_assistant')
        )
        
        kb.add(InlineKeyboardButton("➕ Add to group 📢", url=f"https://t.me/{bot.get_me().username}?startgroup=true"))
        
        kb.add(InlineKeyboardButton("📢 Channel @ECHOPRO1", url="https://t.me/ECHOPRO1"))
    
    return kb


def get_group_welcome_keyboard(language):
    kb = InlineKeyboardMarkup()
    
    if language == 'ar':
        kb.add(
            InlineKeyboardButton("🎬 تحميل فيديو", url=f"https://t.me/{bot.get_me().username}?start"),
            InlineKeyboardButton("🆘 المساعدة", callback_data='help_command')
        )
        kb.add(
            InlineKeyboardButton("🌐 تعيين لغتي", callback_data='change_lang'),
            InlineKeyboardButton("📢 قناتنا", url="https://t.me/ECHOPRO1")
        )
    else:
        kb.add(
            InlineKeyboardButton("🎬 Download Video", url=f"https://t.me/{bot.get_me().username}?start"),
            InlineKeyboardButton("🆘 Help", callback_data='help_command')
        )
        kb.add(
            InlineKeyboardButton("🌐 Set Language", callback_data='change_lang'),
            InlineKeyboardButton("📢 Our Channel", url="https://t.me/ECHOPRO1")
        )
    
    return kb


def get_channel_keyboard():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("📢 انضم للقناة @ECHOPRO1", url="https://t.me/ECHOPRO1"))
    return kb


def get_quality_keyboard(available_qualities, language, message_id):
    kb = InlineKeyboardMarkup(row_width=3)
    
    base_qualities = ['144p', '240p', '360p', '480p', '720p', '1080p', '2160p']
    
    if language == 'ar':
        quality_buttons = []
        quality_buttons.append(InlineKeyboardButton("🔥 أفضل جودة", callback_data=f'quality_best_{message_id}'))
        quality_buttons.append(InlineKeyboardButton("🎵 صوت فقط", callback_data=f'quality_audio_{message_id}'))
        
        for quality in base_qualities:
            quality_buttons.append(InlineKeyboardButton(f"📺 {quality}", callback_data=f'quality_{quality}_{message_id}'))
        
        for i in range(0, len(quality_buttons), 3):
            row_buttons = quality_buttons[i:i+3]
            kb.row(*row_buttons)
        
        kb.add(InlineKeyboardButton("❌ إلغاء", callback_data=f'cancel_{message_id}'))
        
    else:
        quality_buttons = []
        quality_buttons.append(InlineKeyboardButton("🔥 Best Quality", callback_data=f'quality_best_{message_id}'))
        quality_buttons.append(InlineKeyboardButton("🎵 Audio Only", callback_data=f'quality_audio_{message_id}'))
        
        for quality in base_qualities:
            quality_buttons.append(InlineKeyboardButton(f"📺 {quality}", callback_data=f'quality_{quality}_{message_id}'))
        
        for i in range(0, len(quality_buttons), 3):
            row_buttons = quality_buttons[i:i+3]
            kb.row(*row_buttons)
        
        kb.add(InlineKeyboardButton("❌ Cancel", callback_data=f'cancel_{message_id}'))
    
    return kb


def get_available_qualities(info):
    qualities = set(['best', 'audio'])
    base_qualities = ['144p', '240p', '360p', '480p', '720p', '1080p', '2160p']
    
    if info and 'formats' in info:
        formats = info.get('formats', [])
        
        for fmt in formats:
            height = fmt.get('height')
            if height:
                for quality in base_qualities:
                    quality_height = int(quality.replace('p', ''))
                    if height <= quality_height:
                        qualities.add(quality)
                        break
    
    for quality in base_qualities:
        qualities.add(quality)
    
    return list(qualities)


def detect_famous_creator(url, uploader, title, language):
    url_lower = url.lower()
    uploader_lower = uploader.lower() if uploader else ""
    title_lower = title.lower() if title else ""
    
    for creator_id, creator_data in FAMOUS_CREATORS.items():
        for creator_url in creator_data["urls"]:
            if creator_url.lower() in url_lower:
                if language == 'ar':
                    return creator_data["names"][0]
                else:
                    return creator_data["names"][1] if len(creator_data["names"]) > 1 else creator_data["names"][0]
        
        for channel in creator_data["channels"]:
            if channel.lower() in uploader_lower:
                if language == 'ar':
                    return creator_data["names"][0]
                else:
                    return creator_data["names"][1] if len(creator_data["names"]) > 1 else creator_data["names"][0]
        
        for name in creator_data["names"]:
            if name.lower() in title_lower or name.lower() in uploader_lower:
                if language == 'ar':
                    return creator_data["names"][0]
                else:
                    return creator_data["names"][1] if len(creator_data["names"]) > 1 else creator_data["names"][0]
    
    return None


def get_platform_name(url, language):
    url_lower = url.lower()
    
    if 'youtube.com' in url_lower or 'youtu.be' in url_lower:
        return "يوتيوب" if language == 'ar' else "YouTube"
    elif 'instagram.com' in url_lower:
        return "انستجرام" if language == 'ar' else "Instagram"
    elif 'facebook.com' in url_lower or 'fb.watch' in url_lower:
        return "فيسبوك" if language == 'ar' else "Facebook"
    elif 'tiktok.com' in url_lower:
        return "تيك توك" if language == 'ar' else "TikTok"
    elif 'twitter.com' in url_lower or 'x.com' in url_lower:
        return "تويتر" if language == 'ar' else "Twitter"
    else:
        return "المنصة" if language == 'ar' else "Platform"


def get_ydl_options(quality, url):
    base_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': False,
        'ffmpeg_location': FFMPEG_PATH if os.path.exists(FFMPEG_PATH) else None,
        'socket_timeout': 120,
        'retries': 10,
        'fragment_retries': 10,
        'skip_unavailable_fragments': True,
        'extractor_retries': 3,
        'ignoreerrors': True,
        'no_check_certificate': True,
        'prefer_insecure': False,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
        },
    }
    
    url_lower = url.lower()
    
    if quality == 'best':
        base_opts['format'] = 'best'
        base_opts['outtmpl'] = 'video.mp4'
    elif quality == 'audio':
        base_opts['format'] = 'bestaudio'
        base_opts['outtmpl'] = 'audio.%(ext)s'
        base_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]