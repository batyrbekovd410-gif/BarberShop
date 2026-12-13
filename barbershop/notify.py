import json
import urllib.request

from django.conf import settings


def send_telegram(text):
    """Отправка уведомления в Telegram. Если токен не задан — печатает в консоль."""
    token = getattr(settings, 'TELEGRAM_BOT_TOKEN', '')
    chat = getattr(settings, 'TELEGRAM_CHAT_ID', '')
    if not (token and chat):
        print('[notify]', text)
        return
    try:
        req = urllib.request.Request(
            f'https://api.telegram.org/bot{token}/sendMessage',
            json.dumps({'chat_id': chat, 'text': text}).encode(),
            {'Content-Type': 'application/json'})
        urllib.request.urlopen(req, timeout=5)
    except Exception as e:
        print('[telegram error]', e)