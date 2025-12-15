import feedparser
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import time

TOKEN = "8557625758:AAHVgS4BTXGHiGwSmHzo_oxQCGybmJeB_rc"

RSS_URL = "https://www.ipotnews.com/rss/rss.php"

last_title = None  # untuk mencegah kirim berita yang sama

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot Berita Saham Aktif!\n"
        "Aku akan kirim berita saham otomatis 📈"
    )

async def cek_berita(context: ContextTypes.DEFAULT_TYPE):
    global last_title

    feed = feedparser.parse(RSS_URL)

    if not feed.entries:
        return

    berita = feed.entries[0]  # ambil berita TERBARU
    title = berita.title
    link = berita.link

    if title != last_title:
        pesan = f"📰 <b>{title}</b>\n\n🔗 {link}"
        await context.bot.send_message(
            chat_id=context.job.chat_id,
            text=pesan,
            parse_mode="HTML"
        )
        last_title = title

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    # cek berita tiap 60 detik
    app.job_queue.run_repeating(
        cek_berita,
        interval=60,
        first=10,
        chat_id=5122223229
    )

    print("🤖 Bot berita saham sedang berjalan...")
    app.run_polling()

if __name__ == "__main__":
    main()