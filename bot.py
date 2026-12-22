
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    ChatJoinRequestHandler,
    ContextTypes
)
import logging
import os

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

TOKEN = os.getenv("9248628564:AAHIPM-i9H4WJ3FedaqgrHeFzzTNsN9AO-4")

VIP_LINK_1 = "https://t.me/+c6cK0y1bYHc2M2Qy"
VIP_LINK_2 = "https://t.me/+aDx8i46rgz1mMmQy"


async def join(update: Update, context: ContextTypes.DEFAULT_TYPE):

    req = update.chat_join_request

    text = """𝗦𝗶𝘇𝗻𝗶𝗻𝗴 𝗧𝗥𝗔𝗗𝗜𝗡𝗚 Kanalimizga 𝗾𝗼'𝘀𝗵𝗶𝗹𝗶𝘀𝗵 𝘀𝗼'𝗿𝗼𝘃𝗶𝗻𝗴𝗶𝘇 𝗾𝗮𝗯𝘂𝗹 𝗾𝗶𝗹𝗶𝗻𝗱𝗶 ❗️

🎁 𝗦𝗶𝘇𝗴𝗮 𝗯𝗼𝗻𝘂𝘀 𝘀𝗶𝗳𝗮𝘁𝗶𝗱𝗮 𝗯𝗶𝘇𝗻𝗶𝗻𝗴 𝗩𝗜𝗣 𝗞𝗔𝗡𝗔𝗟𝗜𝗠𝗜𝗭 𝘁𝗮𝗾𝗱𝗶𝗺 𝗲𝘁𝗶𝗹𝗮𝗱𝗶!"""

    keyboard = [
        [InlineKeyboardButton("🎁 VIP KANAL 1", url=VIP_LINK_1)],
        [InlineKeyboardButton("🎁 VIP KANAL 2", url=VIP_LINK_2)]
    ]

    try:
        await context.bot.send_message(
            chat_id=req.user_chat_id,
            text=text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            disable_web_page_preview=True
        )

        logging.info(
            "VIP links sent to user %s. Request remains pending.",
            req.from_user.id
        )

    except Exception:
        logging.exception("Message sending error")


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(ChatJoinRequestHandler(join))

    print("BOT MUVAFFAQIYATLI ISHGA TUSHDI!")

    app.run_polling(
        allowed_updates=["chat_join_request"]
    )


if __name__ == "__main__":
    main()
