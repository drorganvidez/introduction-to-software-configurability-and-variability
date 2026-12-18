"""Notification channels. The real delivery is replaced by print."""


class Email:
    def send(self, text):
        print(f"[email] {text}")


class Telegram:
    def send(self, text):
        print(f"[telegram] {text}")


CHANNELS = {"email": Email, "telegram": Telegram}


def create(names):
    return [CHANNELS[n]() for n in names]
