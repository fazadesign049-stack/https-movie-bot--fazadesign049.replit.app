#!/usr/bin/env python3

import logging
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]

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


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    await update.message.reply_html(
        f"👋 Xush kelibsiz, <b>{user.first_name}</b>!\n\n"
        "🎬 Kino kodini yuboring va filmni oling!\n\n"
        "Mavjud buyruqlar:\n"
        "/help - Yordam\n"
        "/info - Bot haqida"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_html(
        "📖 <b>Yordam</b>\n\n"
        "🎬 Kino olish uchun shunchaki <b>kino kodini</b> yuboring!\n\n"
        "Misol: <code>101</code>\n\n"
        "🔹 /start — Botni ishga tushirish\n"
        "🔹 /help — Yordam\n"
        "🔹 /info — Bot haqida ma'lumot"
    )


async def info(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_html(
        "ℹ️ <b>Bot haqida ma'lumot</b>\n\n"
        "🤖 <b>Nomi:</b> Kino boti\n"
        "⚙️ <b>Versiya:</b> 2.0.0\n"
        "🛠 <b>Texnologiya:</b> Python + python-telegram-bot\n"
        "📅 <b>Yaratilgan:</b> 2026"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.video:
        file_id = update.message.video.file_id
        await update.message.reply_text(f"✅ File ID:\n<code>{file_id}</code>", parse_mode="HTML")
        return

    if update.message.document:
        file_id = update.message.document.file_id
        await update.message.reply_text(f"✅ File ID:\n<code>{file_id}</code>", parse_mode="HTML")
        return

    kod = update.message.text.strip()
    if kod in KINOLAR:
        file_id = KINOLAR[kod]
        await update.message.reply_text("🎬 Kino yuklanmoqda, biroz kuting...")
        await context.bot.send_video(
            chat_id=update.effective_chat.id,
            video=file_id,
            caption=f"🎬 Kino kodi: {kod}"
        )
    else:
        await update.message.reply_text(
            "❓ Bunday kodli kino topilmadi.\n"
            "Iltimos, to'g'ri kod yuboring."
        )


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("info", info))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.VIDEO | filters.Document.ALL, handle_message))

    logger.info("Bot ishga tushdi...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
