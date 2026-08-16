from telegram import Update
from database import cursor
import json
from logger import log_activity
from telegram.ext import CommandHandler, ContextTypes, ConversationHandler
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import MessageHandler, filters

succeslogin = "✅ Login Berhasil."
failedLogin = "❌ Login Gagal."
iot = "Berhasil masuk mode IOT"

with open("startcommand.json", "r", encoding="utf-8") as file:
    startcommand = json.load(file)
    
with open("transaksicommand.json", "r", encoding="utf-8") as file:
    transaksicommand = json.load(file)

async def cek_password(update: Update, context: ContextTypes.DEFAULT_TYPE):
    password = update.message.text
    user = update.effective_user.username
    cursor.execute(
        "SELECT password FROM admin WHERE password =%s",
        (password,)
    )
    hasil = cursor.fetchone()    
    if hasil:
        context.user_data[12345] = password
        await update.message.reply_text(succeslogin)
        log_activity(
            user,
            "Berhasil login dengan password"
        )
    else:
        await update.message.reply_text(failedLogin)
        log_activity(
            user,
            "Berhasil login dengan password"
        )
    context.user_data["mode"] = None


async def cek_ussername(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ussername = update.message.text
    user = update.effective_user.username
    log_activity(
        user,
        "Mencoba login"
    )
    cursor.execute(
        "SELECT username FROM admin WHERE username = %s",
        (ussername,)
    )
    hasil = cursor.fetchone()
    if hasil:
        context.user_data["gregori"] = ussername 
        await update.message.reply_text(succeslogin)
        
        log_activity(
        user,
        "Login berhasil"
    )  
    else:
        await update.message.reply_text(failedLogin)
        log_activity(
        user,
        "Login gagal"
    )
    context.user_data["mode"] = None


async def pesan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    teks = update.message.text
    user = update.effective_user.username
    if teks.lower() == "jarvis":
        log_activity(
            user,
            iot
        )
        log_activity(
            user,
            iot
        )
        await update.message.reply_text(
            "Hi sir, that's IOT mode. Ketik /iot untuk melihat project."
        )   
    elif teks.lower() == "login":
        context.user_data["mode"] = "login"
        await update.message.reply_text(
            "Input your ussername:"
        )
        log_activity(
            user,
            "Masuk mode ussername"
        )
    elif context.user_data.get("mode") == "login":
        await cek_ussername(update, context)
    else:
        await update.message.reply_text(
            "Halo! Ketik /start untuk melihat produk atau /info untuk informasi."
        )
        
        
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(startcommand["start"])
    user = update.effective_user.username
    log_activity(
        user,
        "Berhasil masuk mode start"
    )

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(transaksicommand["transaksi"])
    user = update.effective_user.username
    log_activity(
        user,
        "Berhasil masuk mode info"
    )
    
async def iot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("🤖 Robot", callback_data="robot"),
            InlineKeyboardButton("🌡️ Temp", callback_data="temp")
        ],
        [
            InlineKeyboardButton("🚪 Door", callback_data="door")
        ]
    ]
    user = update.effective_user.username
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🔧 Pilih layanan IoT:",
        reply_markup=reply_markup
    )
    log_activity(
        user,
        "Berhasil masuk mode keyboard IOT"
    )
    
async def produk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("Gmail", callback_data="gmail"),
            InlineKeyboardButton("Hotmail", callback_data="hotmail")
        ],
        [
            InlineKeyboardButton("Outlook", callback_data="outlook"),
            InlineKeyboardButton("Jasa", callback_data="jasa")
        ]
    ]
    user = update.effective_user.username
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🔧 Pilih Produk:",
        reply_markup=reply_markup
    )
    log_activity(
        user,
        "Berhasil masuk mode keyboard produk"
    )

    

