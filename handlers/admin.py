from telegram import Update
from telegram.ext import ContextTypes

from utils.auth import is_admin
from keyboards.admin import admin_keyboard


async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):

    print(update.effective_user.id)

    if not is_admin(update.effective_user.id):
        await update.message.reply_text("❌ Siz admin emassiz.")
        return

    await update.message.reply_text(
        "👑 Zafar Online Savdo\n\nAdmin panel",
        reply_markup=admin_keyboard()
    )
