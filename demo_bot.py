import time
from amirapk import Client

TOKEN = "1067843232:tUdlpx-kRCXp2RG3FCv48TGV7bsypFppttQ"

bot = Client(TOKEN)
last_update_id = 0

def send_main_menu(chat_id, text="به ربات نمایشی amirapk خوش آمدید! 👋\nیکی از قابلیت‌های زیر رو انتخاب کنید:"):
    keyboard = {
        "inline_keyboard": [
            [{"text": "📍 ارسال لوکیشن", "callback_data": "location"}, {"text": "📞 ارسال مخاطب", "callback_data": "contact"}],
            [{"text": "✏️ ویرایش همین پیام", "callback_data": "edit"}, {"text": "🗑️ حذف این پیام", "callback_data": "delete"}],
            [{"text": "ℹ️ اطلاعات ربات", "callback_data": "info"}, {"text": "📸 عکس از گالری", "callback_data": "local_photo"}]
        ]
    }
    bot.send_message(chat_id=chat_id, text=text, reply_markup=keyboard)

print("🤖 ربات نمایشی روشن شد!")
print("برای خروج: Ctrl+C")

while True:
    try:
        updates = bot.get_updates(offset=last_update_id + 1, timeout=10)
        
        for update in updates:
            last_update_id = update['update_id']
            
            # ۱. پیام‌های متنی
            if 'message' in update and 'text' in update['message']:
                chat_id = update['message']['chat']['id']
                text = update['message']['text']
                
                if text == '/start':
                    send_main_menu(chat_id)
                else:
                    bot.send_message(chat_id=chat_id, text=f"شما نوشتید: {text}\nبرای دیدن منو دستور /start را بزنید.")
                    
            # ۲. کلیک روی دکمه‌ها
            elif 'callback_query' in update:
                callback_query = update['callback_query']
                callback_id = callback_query['id']
                chat_id = callback_query['message']['chat']['id']
                message_id = callback_query['message']['message_id']
                data = callback_query['data']
                
                bot.answer_callback_query(callback_query_id=callback_id, text="در حال انجام...")
                
                try:
                    if data == "location":
                        bot.send_location(chat_id, 35.6892, 51.3890) # مختصات تهران
                        send_main_menu(chat_id, "لوکیشن ارسال شد! چه کار دیگه‌ای می‌خوای؟")
                        
                    elif data == "contact":
                        bot.send_contact(chat_id, "+989123456789", "پشتیبانی")
                        send_main_menu(chat_id, "مخاطب ارسال شد! چه کار دیگه‌ای می‌خوای؟")
                        
                    elif data == "info":
                        me = bot.get_me()
                        bot.send_message(chat_id, f"نام ربات: {me.get('first_name')}\nیوزرنیم: @{me.get('username')}\nآیدی: {me.get('id')}")
                        send_main_menu(chat_id, "اطلاعات ارسال شد!")
                        
                    elif data == "edit":
                        # ویرایش متن پیام فعلی
                        bot.edit_message_text(chat_id=chat_id, message_id=message_id, text="✏️ این پیام ویرایش شد! (قابلیت editMessageText)")
                        time.sleep(2)
                        send_main_menu(chat_id, "حالا منوی اصلی رو دوباره ساختم!")
                        
                    elif data == "delete":
                        # حذف پیام فعلی
                        bot.delete_message(chat_id=chat_id, message_id=message_id)
                        
                    elif data == "local_photo":
                        # این دکمه رو بعداً با مسیر عکس واقعی گوشیت تنظیم می‌کنیم
                        bot.send_message(chat_id, "برای ارسال عکس از گالری، باید مسیر فایل رو توی کد بذاری.")
                        send_main_menu(chat_id, "به منو برگشتیم.")
                        
                except Exception as e:
                    bot.send_message(chat_id, f"⚠️ خطا:\n{e}")
                    send_main_menu(chat_id)
                
    except Exception as e:
        print(f"❌ خطای اصلی: {e}")
        time.sleep(2)
