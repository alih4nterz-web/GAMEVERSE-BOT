
import os
import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    ContextTypes, filters
)

TOKEN = os.getenv("BOT_TOKEN")

keyboard = [
    ["🎮 پیشنهاد بازی", "🧠 آزمون گیمینگ"],
    ["🤝 پیدا کردن هم‌تیمی", "ℹ️ راهنما"]
]

games = [
    "The Witcher 3",
    "Red Dead Redemption 2",
    "Elden Ring",
    "God of War",
    "The Forest",
    "Cyberpunk 2077"
]

questions = [
    ("سازنده بازی GTA کیست؟", ["Rockstar Games", "Ubisoft", "EA"], 0),
    ("شخصیت اصلی بازی The Witcher کیست؟", ["Arthur", "Geralt", "Kratos"], 1),
    ("بازی Minecraft بیشتر با چه چیزی شناخته می‌شود؟", ["ساخت‌وساز", "مسابقه ماشین", "فوتبال"], 0)
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎮 به GAMEVERSE خوش اومدی!\n\nدنیای بازی‌ها از اینجا شروع می‌شه.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard, resize_keyboard=True
        )
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🎮 پیشنهاد بازی":
        game = random.choice(games)
        await update.message.reply_text(
            f"🔥 پیشنهاد امروز GAMEVERSE:\n\n{game}"
        )

    elif text == "🧠 آزمون گیمینگ":
        q = random.choice(questions)
        context.user_data["answer"] = q[2]
        options = "\n".join(
            f"{i + 1}. {v}" for i, v in enumerate(q[1])
        )
        await update.message.reply_text(
            f"❓ {q[0]}\n\n{options}\n\nشماره جواب رو بفرست."
        )

    elif text == "🤝 پیدا کردن هم‌تیمی":
        await update.message.reply_text(
            "🤝 برای پیدا کردن هم‌تیمی، فعلاً با دوستانت "
            "از طریق گروه تلگرامی GAMEVERSE هماهنگ شو.\n"
            "بخش ثبت‌نام هم‌تیمی در نسخه بعدی اضافه می‌شه."
        )

    elif text == "ℹ️ راهنما":
        await update.message.reply_text(
            "🎮 GAMEVERSE\n"
            "برای شروع /start رو بزن.\n"
            "از دکمه‌های منو استفاده کن."
        )

    elif text in ["1", "2", "3"]:
        answer = context.user_data.get("answer")
        if answer is None:
            await update.message.reply_text(
                "اول از منو آزمون گیمینگ رو انتخاب کن."
            )
        elif int(text) - 1 == answer:
            await update.message.reply_text("✅ آفرین! جواب درست بود.")
            context.user_data.pop("answer", None)
        else:
            await update.message.reply_text("❌ جواب اشتباه بود!")
            context.user_data.pop("answer", None)

    else:
        await update.message.reply_text(
            "از دکمه‌های منو استفاده کن."
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not set!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, menu)
    )

    print("GAMEVERSE is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
