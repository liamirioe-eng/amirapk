import time
from amirapk import Client

TOKEN = "1067843232:tUdlpx-kRCXp2RG3FCv48TGV7bsypFppttQ"

bot = Client(TOKEN)
last_update_id = 0

print("🤖 ربات روشن شد! در حال گوش دادن به پیام‌ها...")
print("برای خروج: Ctrl+C")

while True:
    try:
        updates = bot.get_updates(offset=last_update_id + 1, timeout=10)
        
        for update in updates:
            last_update_id = update['update_id']
            
            if 'message' in update and 'text' in update['message']:
                chat_id = update['message']['chat']['id']
                text = update['message']['text']
                
                print(f"📩 پیام دریافت شد از {chat_id}: {text}")
                
                if text == '/start':
                    keyboard = {
                        "inline_keyboard": [
                            [
                                {"text": "📝 درباره ما", "callback_data": "about"},
                                {"text": "🔗 وب‌سایت", "url": "https://bale.ai"}
                            ],
                            [
                                {"text": "❌ بستن", "callback_data": "close"}
                            ]
                        ]
                    }
                    bot.send_message(
                        chat_id=chat_id, 
                        text="سلام! به ربات تست خوش آمدید. یکی از گزینه‌ها رو انتخاب کنید:", 
                        reply_markup=keyboard
                    )
                    print("✅ پیام با دکمه‌ها ارسال شد.")
                    
                else:
                    bot.send_message(chat_id=chat_id, text=f"شما نوشتید: {text}")
                    print("✅ جواب پیام ارسال شد.")
                    
            elif 'callback_query' in update:
                callback_query = update['callback_query']
                callback_id = callback_query['id']
                chat_id = callback_query['message']['chat']['id']
                message_id = callback_query['message']['message_id']
                data = callback_query['data']
                
                print(f"🖱️ کلیک روی دکمه: {data}")
                
                if data == "about":
                    bot.answer_callback_query(callback_query_id=callback_id, text="اطلاعات ارسال شد.")
                    bot.send_message(chat_id=chat_id, text="ما یک تیم توسعه‌دهنده پایتون هستیم که کتابخانه amirapk رو ساختیم. 🚀")
                    
                elif data == "close":
                    bot.answer_callback_query(callback_query_id=callback_id, text="پیام بسته شد.")
                    bot._call("deleteMessage", chat_id=chat_id, message_id=message_id)
                    print("✅ پیام حذف شد.")
                    
    except Exception as e:
        print(f"❌ خطا: {e}")
        time.sleep(2)
