from telegram import Update
from telegram.ext import ContextTypes

from utils.auth import is_admin


async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if not is_admin(user.id):
        await update.message.reply_text("❌ Siz admin emassiz.")
        return

    text = (
        "👑 Zafar Online Savdo\n\n"
        "Admin paneliga xush kelibsiz.\n\n"
        "Hozircha test versiyasi ishlayapti."
    )

    await update.message.reply_text(text)
