from telegram import ReplyKeyboardMarkup


def admin_keyboard():
    keyboard = [
        ["📦 Mahsulotlar"],
        ["📋 Buyurtmalar"],
        ["💳 To'lovlar"],
        ["📊 Statistika"],
        ["⚙️ Sozlamalar"]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )
