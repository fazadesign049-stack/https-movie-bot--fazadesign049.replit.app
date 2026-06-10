#!/usr/bin/env python3
"""
FAZON TV — Telegram Kino Bot
Foydalanuvchi kod yuboradi, bot film yuboradi.
Avtomatik ishlaydigan versiya (Replit da 24/7)
"""

import logging
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ========================
# BOT TOKENI
# ========================
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# ========================
# KANAL (majburiy a'zolik uchun, ixtiyoriy)
# ========================
KANAL = "@Fazontvbot"  # Kanalingiz username

# ========================
# KINOLAR — kod: file_id
# ========================
KINOLAR = {
    "101": "BAACAgUAAxkBAAMZahHSmYOtNnELUO4PKWejWXk_PJ4AAp0RAAJS7UhU_elkUz3Je6s7BA",
    "102": "BAACAgQAAxkBAAMYahHSmeP0RYda5tZkEbJxiHMtr6MAAvkKAAL2VwFRTxMvD6TBUIU7BA",
    "103": "BAACAgQAAxkBAAMKahHR_axYcGywHjMqP8dtcm-_7aoAAj4LAAJ5wUFTLhdpEvsh5007BA",
    "104": "BAACAgIAAxkBAAMLahHSmX6k1MEjwlJDB0Vdwc62hYQAArk-AAJUI7FIQCcVSnhvtBk7BA",
    "105": "BAACAgQAAxkBAAMMahHSmQABwyhdXGWs_77UEs1vp2P9AAKTCQACEsjoUsfkYd5OAXYlOwQ",
    "106": "BAACAgQAAxkBAAMNahHSmarJ90cn5o71KQABT_YAAeWrGgAClAkAAhLI6FL07RaSV5vm2jsE",
    "107": "BAACAgUAAxkBAAMOahHSmcA1hqmI2ehGkQQzcHjcb1EAAtsFAALIlhhUqCY6Cinc0Cs7BA",
    "108": "BAACAgIAAxkBAAMPahHSmQrp_o4OWCUfrcTwrdRQWLcAAn4hAALOHoFKSHqhg_bMvlY7BA",
    "109": "BAACAgIAAxkBAAMQahHSmYhCdRQpVIneojm-nYGC8YoAAqgnAAIb8YBKZots-uEsDRI7BA",
    "110": "BAACAgQAAxkBAAMRahHSmS3puIyZkOcVqlUsf1TYaJsAAkgQAAJ1k6BRphiaXP8PSto7BA",
    "111": "BAACAgIAAxkBAAMSahHSmfMWvwYF3xTvzCRQQChiBh0AAusHAAKTKbFK7B_Ix7o4ixI7BA",
    "112": "BAACAgQAAxkBAAMTahHSmS88kYSVRZlvcCFdOiMshpwAAuQGAAKEzchTJ7r3Wh6Sr347BA",
    "113": "BAACAgQAAxkBAAMUahHSmZ75dqZeq8BIyqM6he18KssAAswFAALnsdlTThccyGyg4E7BA",
    "114": "BAACAgQAAxkBAAMVahHSmW1NG5AMQFMeIoDEz3ZFFK0AAs0FAALnsdlT2LpsM99wWos7BA",
    "115": "BAACAgQAAxkBAAMWahHSmc4oyBTUV5EbwpBCcmi7EB4AAuAFAALnsdlTDvN08nWNMQABOwQ",
    "116": "BAACAgIAAxkBAAMXahHSmbfDcIKyybtydi23MM4dBVoAAokvAAIktWlLzRe9iT1qSYk7BA",
    "117": "BAACAgIAAxkBAAPCahRpCrvwL9jdZSv3Gqqd-KYELKcAAi8bAAL7QElLGLVYv0XlCNo7BA",
    "118": "BAACAgIAAxkBAAPHahRp6aFBggI0St1E264Fewui9VoAAjYbAAL7QElLAy3qwPmo3p47BA",
    "119": "BAACAgIAAxkBAAPJahRqDtNxIm2Cbn_Xkv0XpSyCzScAAj4bAAL7QElLRNeErD8n5Sw7BA",
    "120": "BAACAgIAAxkBAAPLahRqFmmx0rHpwm6T3WJabw-0q4sAAkYbAAL7QElLxiP6d97L9JE7BA",
}

# Kino nomlari (bilganlaringiz)
KINO_NOMLARI = {
    "101": "Gorilla va Kong: Yangi Imperiya",
    "102": "Sherlok Holms: Sharpa bilan o'yin",
    "103": "Yirtqich & Xishnik",
    # Qolganlarini bilsangiz qo'shing:
    # "104": "Kino nomi",
}


# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    # /start 101 — deeplink orqali kelgan bo'lsa
    if context.args:
        kod = context.args[0]
        await send_movie(update, context, kod)
        return

    keyboard = [[InlineKeyboardButton("🌐 Veb Sayt", url="https://movie-bot--fazadesign049.replit.app")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_html(
        f"👋 Salom, <b>{user.first_name}</b>!\n\n"
        "🎬 <b>FAZON TV</b> ga xush kelibsiz!\n\n"
        "📽 Film ko'rish uchun <b>kino kodini</b> yuboring.\n"
        "Mavjud kodlar: <code>101</code> — <code>120</code>\n\n"
        "Misol: <code>101</code> yuboring",
        reply_markup=reply_markup
    )


# Film yuborish funksiyasi
async def send_movie(update: Update, context: ContextTypes.DEFAULT_TYPE, kod: str):
    chat_id = update.effective_chat.id

    if kod not in KINOLAR:
        await update.message.reply_text(
            "❌ Bunday kod topilmadi.\n"
            "Mavjud kodlar: 101 — 120\n\n"
            "To'g'ri kod yuboring!"
        )
        return

    file_id = KINOLAR[kod]
    nom = KINO_NOMLARI.get(kod, f"Kino {kod}")

    # Yuborilmoqda xabari
    msg = await update.message.reply_text(f"⏳ <b>{nom}</b> yuborilmoqda...", parse_mode="HTML")

    try:
        # file_id ga qarab tur aniqlash
        if file_id.startswith("BAACAgU") or file_id.startswith("BAACU"):
            await context.bot.send_video(
                chat_id=chat_id,
                video=file_id,
                caption=f"🎬 <b>{nom}</b>\n\n📺 @Fazontvbot",
                parse_mode="HTML"
            )
        else:
            await context.bot.send_document(
                chat_id=chat_id,
                document=file_id,
                caption=f"🎬 <b>{nom}</b>\n\n📺 @Fazontvbot",
                parse_mode="HTML"
            )

        # "Yuborilmoqda" xabarini o'chirish
        await msg.delete()

    except Exception as e:
        logger.error(f"Xato: {e}")
        await msg.edit_text("❌ Xato yuz berdi. Keyinroq urinib ko'ring.")


# Kod xabarini qabul qilish
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text in KINOLAR:
        await send_movie(update, context, text)
    else:
        await update.message.reply_text(
            "❓ Kino kodi topilmadi.\n\n"
            "Mavjud kodlar: <code>101</code> — <code>120</code>\n"
            "Misol: <code>105</code> yuboring",
            parse_mode="HTML"
        )


# /list — barcha kinolar ro'yxati
async def list_movies(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "🎬 <b>Mavjud kinolar:</b>\n\n"
    for kod in KINOLAR:
        nom = KINO_NOMLARI.get(kod, f"Kino {kod}")
        text += f"<code>{kod}</code> — {nom}\n"
    text += "\nKodni yuboring va filmni oling! 🍿"
    await update.message.reply_html(text)


# Health check endpoint uchun
async def health_check(context: ContextTypes.DEFAULT_TYPE):
    """Bot 24/7 faol bo'lishini ta'minlash uchun"""
    logger.info("✅ Bot sog'lom va faol!")


async def main():
    """Async main funksiyasi"""
    # Application yaratish
    app = Application.builder().token(BOT_TOKEN).build()

    # Handlers qo'shish
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("list", list_movies))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Health check uchun job (har 10 daqiqada)
    app.job_queue.run_repeating(health_check, interval=600, first=10)

    logger.info("🚀 FAZON TV bot ishga tushdi... (24/7 MODE)")
    logger.info(f"✅ BOT TOKEN: {BOT_TOKEN[:10]}..." if BOT_TOKEN != "YOUR_BOT_TOKEN_HERE" else "⚠️  BOT TOKEN sozlanmagan!")

    # Botni infinity polling da ishlatish
    async with app:
        await app.start()
        logger.info("⚙️  Bot updatalar uchun tinglayapti...")
        await app.updater.start_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot to'xtatildi.")
    except Exception as e:
        logger.error(f"Xatolik: {e}")
