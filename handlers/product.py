import os
from database import cursor
from telegram import Update
from telegram.ext import ContextTypes
from logger import log_activity

notfoundProduct = "Produk tidak ditemukan."

async def gmail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    querymail = update.callback_query
    user = update.effective_user.username
    await querymail.answer()
    log_activity(
        user,
        "Mengklik Keyboard Gmail"
    )
    cursor.execute(
        "SELECT harga, garansi, caption, foto "
        "FROM products "
        "WHERE nama=%s",
        ("Gmail Fresh",)
    )
    data = cursor.fetchone()
    if data is None:
        await querymail.message.reply_text(notfoundProduct)
        return
    harga, garansi, caption, foto = data
    if not os.path.exists(foto):
        await querymail.message.reply_text(
            f"❌ File foto tidak ditemukan: {foto}"
        )
        return
    await querymail.message.delete()
    log_activity(
        user,
        "Berhasil menampilkan gmail"
    )
    with open(foto, "rb") as file_foto:
        await querymail.message.reply_photo(
            photo=file_foto,
            caption=(
                f"📧 Gmail Fresh\n\n"
                f"Harga: {harga}\n"
                f"Garansi: {garansi}\n\n"
                f"{caption}"
            )
        )

async def outlook(update: Update, context: ContextTypes.DEFAULT_TYPE):
    querylook = update.callback_query
    await querylook.answer()
    cursor.execute(
        "SELECT harga, garansi, caption, foto "
        " FROM products "
        " WHERE nama=%s",
        ("Outlook Fresh",)
    )
    data = cursor.fetchone()
    if data is None:
        await querylook.message.reply_text(notfoundProduct)
        return
    harga, garansi, caption, foto = data
    if not os.path.exists(foto):
        await querylook.message.reply_text(
            f"❌ File foto tidak ditemukan: {foto}"
        )
        return
    await querylook.message.delete()
    with open(foto, "rb") as file_foto:
        await querylook.message.reply_photo(
            photo=file_foto,
            caption=(
                f"📧 Outlook Fresh\n\n"
                f"Harga: {harga}\n"
                f"Garansi: {garansi}\n\n"
                f"{caption}"
            )
        )


async def hotmail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    queryhot = update.callback_query
    await queryhot.answer()
    cursor.execute(
        "SELECT harga, garansi, caption, foto FROM products WHERE nama=%s",
        ("Hotmail Fresh",)
    )
    data = cursor.fetchone()
    if data is None:
        await queryhot.message.reply_text(notfoundProduct)
        return
    harga, garansi, caption, foto = data
    await queryhot.message.delete()
    if not os.path.exists(foto):
        await queryhot.message.reply_text(
            f"❌ File foto tidak ditemukan: {foto}"
        )
        return
    with open(foto, "rb") as file_foto:
        await queryhot.message.reply_photo(
            photo=file_foto,
            caption=(
                f"📧 Hotmail Fresh\n\n"
                f"Harga: {harga}\n"
                f"Garansi: {garansi}\n\n"
                f"{caption}"
            )
        )


async def jasa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    querysa = update.callback_query
    await querysa.answer()
    cursor.execute(
        "SELECT harga, garansi, caption, foto FROM products WHERE nama=%s",
        ("Jasa",)
    )
    data = cursor.fetchone()
    if data is None:
        await querysa.message.reply_text(notfoundProduct)
        return
    harga, garansi, caption, foto = data
    await querysa.message.delete()
    if not os.path.exists(foto):
        await querysa.message.reply_text(
            f"❌ File foto tidak ditemukan: {foto}"
        )
        return
    with open(foto, "rb") as file_foto:
        await querysa.message.reply_photo(
            photo=file_foto,
            caption=(
                f"📧 Jasa\n\n"
                f"Harga: {harga}\n"
                f"Garansi: {garansi}\n\n"
                f"{caption}"
            )
        )


async def door(update: Update, context: ContextTypes.DEFAULT_TYPE):
    querydoor = update.callback_query
    await querydoor.answer()
    cursor.execute(
        "SELECT harga, garansi, caption, foto FROM products WHERE nama=%s",
        ("Door",)
    )
    data = cursor.fetchone()
    if data is None:
        await querydoor.message.reply_text(notfoundProduct)
        return
    harga, garansi, caption, foto = data
    await querydoor.message.delete()
    await querydoor.message.reply_text(
        f"Door\n\n"
        f"Harga: {harga}\n"
        f"Garansi: {garansi}\n\n"
        f"{caption}"
    )


async def robot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    querybot = update.callback_query
    await querybot.answer()
    cursor.execute(
        "SELECT harga, garansi, caption, foto FROM products WHERE nama=%s",
        ("Robot",)
    )
    data = cursor.fetchone()
    if data is None:
        await querybot.message.reply_text(notfoundProduct)
        return
    harga, garansi, caption, foto = data
    await querybot.message.delete()
    await querybot.message.reply_text(
        f"Robot\n\n"
        f"Harga: {harga}\n"
        f"Garansi: {garansi}\n\n"
        f"{caption}"
    )


async def temp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    querytemp = update.callback_query
    await querytemp.answer()
    cursor.execute(
        "SELECT harga, garansi, caption, foto FROM products WHERE nama=%s",
        ("Temperature",)
    )
    data = cursor.fetchone()
    if data is None:
        await querytemp.message.reply_text(notfoundProduct)
        return
    harga, garansi, caption, foto = data
    await querytemp.message.delete()
    await querytemp.message.reply_text(
        f"🌡️ Temperature\n\n"
        f"Harga: {harga}\n"
        f"Garansi: {garansi}\n\n"
        f"{caption}"
    )