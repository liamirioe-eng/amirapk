from amirapk import Client

TOKEN = "1067843232:tUdlpx-kRCXp2RG3FCv48TGV7bsypFppttQ"

with Client(TOKEN) as bot:
    # پیدا کردن پیام‌های جدید
    updates = bot.get_updates()
    
    for update in updates:
        if 'message' in update and 'text' in update['message']:
            chat_id = update['message']['chat']['id']
            text = update['message']['text']
            
            if text == '/start':
                # ساخت کیبورد شیشه‌ای (Inline Keyboard)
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
                
                # ارسال پیام با کیبورد
                bot.send_message(
                    chat_id=chat_id,
                    text="سلام! به ربات تست خوش آمدید. لطفاً یکی از گزینه‌ها رو انتخاب کنید:",
                    reply_markup=keyboard
                )
                print(f"✅ پیام با دکمه برای {chat_id} ارسال شد.")
