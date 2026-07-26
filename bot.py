from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, CommandHandler, filters

BOT_TOKEN = "8692924454:AAGAbj1mIsUjyV3hLoY3nv6l63kknXHw_KM"

RULES = [(["price", "qeemat", "rate"], "Hamari services 2000 PKR se shuru hoti hain. Detail ke liye packages likhein."), (["location", "address", "jaga"], "Hum online kaam karte hain, koi physical office nahi. Aap kahin se bhi contact kar sakte hain."), (["hours", "time", "waqt"], "Hum Subah 9 se Raat 9 tak available hain, 7 din."), (["package", "packages"], "3 packages hain: Basic 2000, Standard 5000, Premium 10000. Konsa dekhna chahenge?"), (["thanks", "shukriya", "thankyou"], "Khushi hui madad kar ke! Kuch aur poochna ho to batayein.")]

def get_reply(text):
    lower = text.lower()
    for keywords, reply in RULES:
        if any(k in lower for k in keywords):
            return reply
    return "Maazrat, yeh samajh nahi aaya. price, packages, hours ya location try karein."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Assalam-o-Alaikum! Main JawabBot hoon. Kuch bhi likh kar bhejein.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply = get_reply(update.message.text)
    await update.message.reply_text(reply)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot chal raha hai")
    app.run_polling()

if __name__ == "__main__":
    main()

