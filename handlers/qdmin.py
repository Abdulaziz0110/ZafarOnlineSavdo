from telegram import Update
from telegram.ext import ContextTypes

from utils.auth import is_admin
from database import add_product, get_products


async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("❌ Siz admin emassiz.")
        return

    text = (
        "👑 ADMIN PANEL\n\n"
        "/add - Mahsulot qo'shish\n"
        "/products - Mahsulotlar ro'yxati"
    )

    await update.message.reply_text(text)


async def add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        return

    if len(context.args) == 0:
        await update.message.reply_text(
            "Namuna:\n/add Bodom|Kaliforniya bodomi|185000"
        )
        return

    try:
        data = " ".join(context.args)
        name, description, price = data.split("|")

        add_product(
            name.strip(),
            description.strip(),
            int(price)
        )

        await update.message.reply_text("✅ Mahsulot saqlandi.")

    except Exception as e:
        await update.message.reply_text(f"❌ Xato:\n{e}")


async def products(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        return

    items = get_products()

    if not items:
        await update.message.reply_text("📦 Mahsulotlar yo'q.")
        return

    text = "📦 Mahsulotlar\n\n"

    for item in items:
        text += f"{item[0]}. {item[1]} — {item[2]:,} so'm\n"

    await update.message.reply_text(text)
