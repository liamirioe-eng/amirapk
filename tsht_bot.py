import time
from amirapk import Client, InlineKeyboardBuilder, ReplyKeyboardBuilder

TOKEN = "1067843232:tUdlpx-kRCXp2RG3FCv48TGV7bsypFppttQ"
bot = Client(TOKEN)
last_update_id = 0

print("🤖 ربات تشت روشن شد!")

while True:
    try:
        updates = bot.get_updates(offset=last_update_id + 1, timeout=10)
        
        for update in updates:
            last_update_id = update['update_id']
            
            if 'message' in update and 'text' in update['message']:
                chat_id = update['message']['chat']['id']
                text = update['message']['text']
                
                if text == '/start':
                    r_kb = ReplyKeyboardBuilder(resize=True)
                    r_kb.row("🛁 تشت")
                    r_kb.row("گزینه دو", "گزینه سه")
                    
                    bot.send_message(
                        chat_id=chat_id, 
                        text="سلام! به ربات تشت خوش آمدی. یکی از گزینه‌ها رو انتخاب کن:", 
                        reply_markup=r_kb.build()
                    )
                
                elif text == "🛁 تشت":
                    kb = InlineKeyboardBuilder()
                    # استفاده از style (نه color) طبق مستندات بله
                    kb.row(
                        {"text": "🔴 قرمز", "callback_data": "red", "style": "danger"},
                        {"text": "🔵 آبی", "callback_data": "blue", "style": "primary"}
                    )
                    kb.row(
                        {"text": "🟢 سبز", "callback_data": "green", "style": "success"},
                        {"text": "⚪ بدون رنگ", "callback_data": "none"}
                    )
                    
                    bot.send_message(chat_id, "یه رنگ انتخاب کن:", reply_markup={"remove_keyboard": True})
                    bot.send_message(chat_id, "رنگ‌ها:", reply_markup=kb.build())
                    
            elif 'callback_query' in update:
                callback_query = update['callback_query']
                callback_id = callback_query['id']
                chat_id = callback_query['message']['chat']['id']
                data = callback_query['data']
                
                if data == "tsht":
                    bot.answer_callback_query(callback_query_id=callback_id, text="تشت رو زدی! 🛁")
                    
                    kb = InlineKeyboardBuilder()
                    kb.row(
                        {"text": "🔴 قرمز", "callback_data": "red", "style": "danger"},
                        {"text": "🔵 آبی", "callback_data": "blue", "style": "primary"}
                    )
                    kb.row(
                        {"text": "🟢 سبز", "callback_data": "green", "style": "success"},
                        {"text": "⚪ بدون رنگ", "callback_data": "none"}
                    )
                    
                    bot.send_message(chat_id=chat_id, text="چه رنگی؟ 🎨", reply_markup=kb.build())
                
                elif data in ["red", "blue", "green", "none"]:
                    bot.answer_callback_query(callback_query_id=callback_id, text="انتخاب شد!")
                    bot.send_message(chat_id=chat_id, text=f"رنگ {data} انتخاب شد! 🎨")

    except Exception as e:
        print(f"❌ خطا: {e}")
        time.sleep(2)
