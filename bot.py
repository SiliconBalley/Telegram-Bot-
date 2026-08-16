from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from telegram import Update
from handlers.startfile import start, info, iot, produk, pesan, cek_ussername
from handlers.product import gmail, outlook, hotmail, jasa, door, temp, robot
from telegram.ext import ContextTypes
from telegram.ext import MessageHandler, filters
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application
TOKEN = "7628020806:AAHCrHMJ7zICkpPPdP0DMym-Do7kIsrEsR8"

app = Application.builder().token(TOKEN).build()

# START
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("info", info))

# PRODUCT
app.add_handler(CallbackQueryHandler(gmail, pattern="gmail"))
app.add_handler(CallbackQueryHandler(outlook, pattern="outlook"))
app.add_handler(CallbackQueryHandler(hotmail, pattern="hotmail"))
app.add_handler(CallbackQueryHandler(jasa, pattern="jasa"))

# IOT
app.add_handler(CommandHandler("iot", iot))
app.add_handler(CallbackQueryHandler(door, pattern="door"))
app.add_handler(CallbackQueryHandler(robot, pattern="robot"))
app.add_handler(CallbackQueryHandler(temp, pattern="temp"))
app.add_handler(CommandHandler("produk", produk))

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, pesan)
)
app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, cek_ussername)
)

app.run_polling()