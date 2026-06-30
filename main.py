from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from config import BOT_TOKEN
from database import init_db
from handlers.admin import admin_panel, add, products

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    await update.message.reply_text(
        f"Assalomu alaykum, {user.first_name}!\n\n"
        f"🤖 Zafar Online Savdo botiga xush kelibsiz!\n\n"
        f"Sizning Telegram ID: {user.id}"
    )

    print(f"/start -> {user.id}")


def main():
    if not BOT_TOKEN:
        print("❌ BOT_TOKEN topilmadi! .env faylini tekshiring.")
        return

    init_db()
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(CommandHandler("admin", admin_panel))

    app.add_handler(CommandHandler("add", add))
    
    app.add_handler(CommandHandler("products", products))

    print("✅ Bot ishga tushdi...")

    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
