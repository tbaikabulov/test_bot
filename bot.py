import os
import re
import sys

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

load_dotenv()

DASHBOARD_ANSWER = (
    "Дашборд (dashboard) — это визуальная панель с ключевыми метриками, "
    "графиками и таблицами.\n\n"
    "Он помогает аналитику быстро увидеть текущее состояние бизнеса, "
    "отследить динамику показателей и принять решение на основе данных, "
    "не уходя в детальные отчёты."
)

NUMBER_PATTERN = re.compile(r"-?\d+(?:[.,]\d+)?")


def parse_two_numbers(text: str):
    matches = NUMBER_PATTERN.findall(text.replace(",", "."))
    if len(matches) != 2:
        return None
    return float(matches[0]), float(matches[1])


def is_dashboard_question(text: str) -> bool:
    normalized = text.strip().lower().replace("ё", "е")
    return "что такое дешборд" in normalized or "что такое dashboard" in normalized


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Привет, аналитик")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text or ""

    if is_dashboard_question(text):
        await update.message.reply_text(DASHBOARD_ANSWER)
        return

    numbers = parse_two_numbers(text)
    if numbers is not None:
        result = numbers[0] + numbers[1]
        if result.is_integer():
            result_text = str(int(result))
        else:
            result_text = str(result)
        await update.message.reply_text(f"Я посчитал результат, вот он: {result_text}")
        return

    await update.message.reply_text(
        "Отправь два числа, например: 12 8\n"
        'Или спроси: "Что такое дешборд"'
    )


def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        print("Укажите BOT_TOKEN в файле .env")
        sys.exit(1)

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Бот запущен...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
