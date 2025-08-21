# -------------------- الجزء الأول: استيراد المكتبات --------------------
# نستدعي الأدوات التي سنستخدمها من مكتبة التليجرام
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp # نستدعي مكتبة تنزيل الفيديوهات
import os # نستدعي مكتبة التعامل مع الملفات ونظام التشغيل

# -------------------- الجزء الثاني: تعريف المتغيرات الأساسية --------------------
# تم وضع التوكن الخاص ببوتك هنا
BOT_TOKEN = "8347810051:AAHmEQo523MeNt4daBI-ymJUjpGiVsfsQ9w"

# -------------------- الجزء الثالث: تعريف دوال الأوامر --------------------

# هذه الدالة سيتم تنفيذها عندما يرسل المستخدم الأمر /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.message.from_user.first_name # نحصل على اسم المستخدم
    # نرسل رسالة ترحيبية للمستخدم
    await update.message.reply_text(f"أهلاً بك يا {user_name}!\nأرسل لي رابط فيديو تيك توك لأقوم بتنزيله.")

# هذه الدالة سيتم تنفيذها عندما يرسل المستخدم أي رسالة نصية (ليست أمرًا)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # نحصل على نص الرسالة التي أرسلها المستخدم
    message_text = update.message.text
    
    # نتحقق إذا كانت الرسالة تحتوي على رابط تيك توك
    if "tiktok.com" in message_text:
        await update.message.reply_text("جاري تحميل الفيديو، يرجى الانتظار...")
        
        video_file = None # نُعرّف المتغير مسبقًا
        try:
            # إعدادات مكتبة التنزيل
            ydl_opts = {
                'outtmpl': '%(id)s.%(ext)s', # اسم الملف سيكون ID الفيديو
                'format': 'best' # اختيار أفضل جودة
            }
            
            # نقوم ببدء عملية التنزيل
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(message_text, download=True)
                video_file = ydl.prepare_filename(info)

            # (التحسين) نفتح الملف ونرسله بطريقة آمنة تضمن إغلاقه
            with open(video_file, 'rb') as video_to_send:
                await update.message.reply_video(video=video_to_send, caption="تم التحميل بنجاح! ✅")
        
        except Exception as e:
            # في حال حدوث خطأ أثناء التنزيل، نرسل رسالة خطأ
            print(e) # نطبع الخطأ في الـ Terminal لنعرف ما المشكلة
            await update.message.reply_text("عذراً، حدث خطأ أثناء محاولة تنزيل الفيديو. تأكد من أن الرابط صحيح.")
        
        finally:
            # (التحسين) هذا الجزء سيتم تنفيذه دائمًا لحذف الملف بعد الانتهاء
            # نتأكد أن الملف موجود قبل محاولة حذفه لتجنب الأخطاء
            if video_file and os.path.exists(video_file):
                os.remove(video_file)

    else:
        # إذا كانت الرسالة لا تحتوي على رابط تيك توك
        await update.message.reply_text("الرجاء إرسال رابط فيديو تيك توك صالح.")


# -------------------- الجزء الرابع: تشغيل البوت --------------------
def main():
    print("البوت بدأ بالعمل...")
    
    # نقوم بإنشاء "التطبيق" وربطه بالتوكن الخاص بنا
    application = Application.builder().token(BOT_TOKEN).build()

    # نضيف "معالج الأوامر" الذي يستمع لأمر /start وينفذ دالة start
    application.add_handler(CommandHandler("start", start))

    # نضيف "معالج الرسائل" الذي يستمع للرسائل النصية وينفذ دالة handle_message
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # هذا السطر يجعل البوت يعمل بشكل مستمر ويستقبل التحديثات من تليجرام
    application.run_polling()


# هذا السطر يتأكد من أن دالة main() سيتم تشغيلها فقط عندما نقوم بتشغيل الملف مباشرة
if __name__ == "__main__":
    main()
