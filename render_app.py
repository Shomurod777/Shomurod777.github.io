import hmac
import json
import logging
import os

from flask import Flask, abort, jsonify, request
import telebot

from bot import BOT_USERNAME, bot, create_database


logger = logging.getLogger(__name__)
app = Flask(__name__)
webhook_secret = os.getenv("BOT_WEBHOOK_SECRET", "")
public_url = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")

if not webhook_secret:
    raise RuntimeError("BOT_WEBHOOK_SECRET Render Secret sifatida o'rnatilishi kerak.")
if not public_url:
    raise RuntimeError("RENDER_EXTERNAL_URL Render Web Service muhitida mavjud bo'lishi kerak.")

create_database()
webhook_url = f"{public_url}/telegram"
bot.set_webhook(
    url=webhook_url,
    secret_token=webhook_secret,
    drop_pending_updates=False,
)
logger.info("Telegram webhook sozlandi: %s (%s)", webhook_url, BOT_USERNAME)


@app.get("/")
@app.get("/health")
def health_check():
    return jsonify(status="ok", bot=BOT_USERNAME)


@app.post("/telegram")
def telegram_webhook():
    received_secret = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    if not hmac.compare_digest(received_secret, webhook_secret):
        abort(403)

    payload = request.get_data(as_text=True)
    try:
        update_data = json.loads(payload)
        update = telebot.types.Update.de_json(update_data)
    except (TypeError, ValueError, json.JSONDecodeError):
        return jsonify(error="invalid Telegram update"), 400

    if update is None:
        return jsonify(error="empty Telegram update"), 400

    try:
        bot.process_new_updates([update])
    except Exception:
        logger.exception("Telegram webhook yangilanishini qayta ishlashda xato")
        return jsonify(error="update processing failed"), 500

    return jsonify(ok=True)
