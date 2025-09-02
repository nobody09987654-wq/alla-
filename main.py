from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔑 Bot tokeningizni shu yerga yozing
BOT_TOKEN = 7832412035:AAFVc6186iqlNE_HS60u11tdCzC8pvCQ02c

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Assalomu alaykum! Men ishlayapman ✅")

# Oddiy echo (nimani yozsangiz, o‘sha qaytadi)
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"Siz yozdingiz: {text}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Handlerlar
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Botni ishga tushurish
    app.run_polling()

if __name__ == "__main__":
    main()
