import threading
import time
import urllib.request


def keep_alive():
  while True:
    time.sleep(600)  # Ждать 10 минут
    try:
      urllib.request.urlopen('https://my-tg-bot-e51h.onrender.com')
    except Exception:
      pass


# Запускаем авто-пинг в фоновом потоке
threading.Thread(target=keep_alive, daemon=True).start()
import os, threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

def run_dummy_server():
    server = HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 10000))), SimpleHTTPRequestHandler)
    server.serve_forever()

threading.Thread(target=run_dummy_server, daemon=True).start()
import requests
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# Вместо кавычек вставь свои настоящие токены
TOKEN = "8656692922:AAFRtOdOGu6jKgY0NRq8plchaq6OvrN4w8I"
API_KEY = "sk-subaxis-l4WWCfS5LhZs5X0M3WijQgqC3dyY8i-XYtc_XD6wqH0"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я GLM бот. Напиши вопрос.")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    response = requests.post(
        "https://api.subaxis.dev/v1/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": "glm-5.2",
            "messages": [{"role": "user", "content": user_text}],
        },
    )
    result = response.json()
    reply = result["choices"][0]["message"]["content"]
    await update.message.reply_text(reply)


if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )
    app.run_polling()
