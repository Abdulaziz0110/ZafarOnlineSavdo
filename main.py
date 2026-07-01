from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from config import BOT_TOKEN
from database import init_db
from handlers.admin import admin_panel


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    await update.message.reply_text(
        f"Assalomu alaykum, {user.first_name}!\n\n"
        f"🤖 Zafar Online Savdo botiga xush kelibsiz!\n\n"
        f"Sizga qanday yordam bera olaman?"
    )


def main():

    if not BOT_TOKEN:
        print("BOT TOKEN topilmadi!")
        return

    init_db()

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin_panel))

    print("✅ Bot ishga tushdi")

    app.run_polling()


if __name__ == "__main__":
    main()
