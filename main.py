import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_ID"])
CHANNEL_ID = os.environ["CHANNEL_ID"]

async def check_member(user_id, context):
    try:
        member = await context.bot.get_chat_member(
            CHANNEL_ID, user_id
        )
        return member.status in (
            "member", "administrator", "creator"
        )
    except Exception:
        return False

async def start(update: Update, context):
    user = update.effective_user

    if not await check_member(user.id, context):
        await update.message.reply_text(
            "ابتدا باید عضو کانال باشی."
        )
        return

    await update.message.reply_text(
        "سلام! پیام ناشناست رو بفرست 🖤"
    )

async def receive(update: Update, context):
    user = update.effective_user

    if not await check_member(user.id, context):
        await update.message.reply_text(
            "ابتدا عضو کانال شو."
        )
        return

    if update.message.text:
        await context.bot.send_message(
            ADMIN_ID,
            "📩 پیام ناشناس:\n\n" + update.message.text
        )
        await update.message.reply_text(
            "پیامت ارسال شد 🖤"
        )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            receive
        )
    )
    app.run_polling()

if __name__ == "__main__":
    main()
