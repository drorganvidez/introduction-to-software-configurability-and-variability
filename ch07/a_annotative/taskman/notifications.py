"""Notification channels. The real delivery is replaced by print."""

# #if Email
def notify_email(text):
    print(f"[email] {text}")
# #endif

# #if Telegram
def notify_telegram(text):
    print(f"[telegram] {text}")
# #endif
