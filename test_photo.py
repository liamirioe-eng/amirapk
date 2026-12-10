from amirapk import Client

TOKEN = "1067843232:tUdlpx-kRCXp2RG3FCv48TGV7bsypFppttQ"
bot = Client(TOKEN)

# پیدا کردن chat_id از آخرین پیام‌ها
updates = bot.get_updates()
if not updates:
    print("❌ هیچ پیامی پیدا نشد. اول توی بله به ربات پیام بده.")
else:
    chat_id = updates[-1]['message']['chat']['id']
    print(f"Chat ID پیدا شد: {chat_id}")
    
    # ارسال عکس از اینترنت
    print("در حال ارسال عکس...")
    result = bot.send_photo(
        chat_id=chat_id,
        photo = "/storage/emulated/0/DCIM/Camera/۲۰۲۴۰۸۰۲_۱۱۳۰۲۹.jpg" ,
        caption="این یه عکس تست از کتابخانه amirapk هست! 📸"
    )
    print("✅ عکس با موفقیت ارسال شد!")
