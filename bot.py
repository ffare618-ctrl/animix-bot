import requests
import time
import os

TOKEN = os.environ.get("BALE_TOKEN")

if not TOKEN:
    raise SystemExit("BALE_TOKEN is missing!")

API = f"https://tapi.bale.ai/bot{TOKEN}/"
offset = 0

def send(chat_id, text, keyboard=None):
    data = {"chat_id": chat_id, "text": text}
    if keyboard:
        data["reply_markup"] = keyboard
    requests.post(API + "sendMessage", json=data, timeout=40)

def menu():
    return {
        "keyboard": [
            [{"text": "😂 سرگرمی"}, {"text": "👤 پروفایل"}],
            [{"text": "🧰 ابزارها"}, {"text": "📊 آمار ربات"}]
        ],
        "resize_keyboard": True
    }

while True:
    try:
        result = requests.get(
            API + "getUpdates",
            params={"offset": offset + 1, "timeout": 30},
            timeout=40
        ).json()

        for update in result.get("result", []):
            offset = update["update_id"]
            msg = update.get("message", {})
            chat = msg.get("chat", {}).get("id")
            text = msg.get("text", "")

            if not chat:
                continue

            if text == "/start":
                send(chat, "سلام! 👋 به ANIMIX BOT خوش اومدی!", menu())
            elif text == "😂 سرگرمی":
                send(chat, "😂 بخش سرگرمی به‌زودی فعال می‌شه!", menu())
            elif text == "👤 پروفایل":
                user = msg.get("from", {})
                send(chat, f"👤 نام: {user.get('first_name', 'کاربر')}\n🆔 شناسه: {user.get('id', 'نامشخص')}", menu())
            elif text == "🧰 ابزارها":
                send(chat, "🧰 ابزارها به‌زودی فعال می‌شن!", menu())
            elif text == "📊 آمار ربات":
                send(chat, "📊 آمار در نسخه‌های بعدی فعال می‌شه!", menu())
            else:
                send(chat, "از دکمه‌های منو استفاده کن یا /start رو بزن.", menu())

    except Exception as e:
        print("خطا:", e)
        time.sleep(3)
