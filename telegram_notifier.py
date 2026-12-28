import os
import requests

# Tus credenciales oficiales integradas para evitar errores
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_telegram_alert(message, reply_markup=None):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID: return
    
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    if reply_markup:
        payload["reply_markup"] = reply_markup
        
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Error enviando alerta Telegram: {e}")

def build_approval_buttons():
    return {
        "inline_keyboard": [
            [
                {"text": "✅ Aprobar Orden", "callback_data": "APPROVE_TRADE"},
                {"text": "❌ Rechazar", "callback_data": "REJECT_TRADE"}
            ]
        ]
    }