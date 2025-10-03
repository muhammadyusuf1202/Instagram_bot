# import logging
# from aiogram import Bot, Dispatcher, executor, types
# from instagrapi import Client

# API_TOKEN = "8411632332:AAFCeySiOAgap8KTxAeAkNFUghw0Fady0p4"

import logging
from aiogram import Bot, Dispatcher, executor, types
import instaloader

API_TOKEN = "8411632332:AAFCeySiOAgap8KTxAeAkNFUghw0Fady0p4"  # <-- o'z bot tokeningizni yozing

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Instaloader obyekti
L = instaloader.Instaloader()

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.answer(
        "👋 Salom!\n"
        "Menga *Instagram post linki* yuboring, men esa videoni qaytaraman.\n\n"
        "Masalan:\nhttps://www.instagram.com/p/xxxxxxxxx/"
    )

@dp.message_handler(lambda message: "instagram.com" in message.text)
async def download_instagram(message: types.Message):
    url = message.text.strip()
    try:
        shortcode = url.split("/")[-2]   # Linkdan post ID olish
        post = instaloader.Post.from_shortcode(L.context, shortcode)

        if post.is_video:
            await message.answer("📥 Yuklab olayapman...")
            await message.answer_video(post.video_url)
        else:
            await message.answer("❌ Bu postda video yo‘q, faqat rasm bor.")
    except Exception as e:
        await message.answer(f"❌ Xatolik: {str(e)}")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
