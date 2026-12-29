import asyncio
import os
import re
import urllib.parse

from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
BASE_URL = "https://cora64793-prog.github.io/incluzives-anim/"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

TRIGGER_RE = re.compile(r"^\.(?:тап|для тебя)(?:\s+(.+))?$", re.IGNORECASE)


def make_kb(text: str) -> InlineKeyboardMarkup:
    url = f"{BASE_URL}?text={urllib.parse.quote(text)}"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="открыть", web_app=WebAppInfo(url=url))]
        ]
    )


@dp.business_message()
async def on_business_message(message: types.Message):
    if not message.business_connection_id or not message.text:
        return

    match = TRIGGER_RE.match(message.text.strip())
    if not match:
        return

    custom_text = (match.group(1) or "для тебя").strip()[:40]

    try:
        await bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=message.message_id,
            business_connection_id=message.business_connection_id,
            text=f"{custom_text} 🌸",
            reply_markup=make_kb(custom_text),
        )
    except Exception:
        await bot.send_message(
            chat_id=message.chat.id,
            business_connection_id=message.business_connection_id,
            text=f"{custom_text} 🌸",
            reply_markup=make_kb(custom_text),
        )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
