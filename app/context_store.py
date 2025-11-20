# app/context_store.py
from collections import deque

class ContextStore:
    def __init__(self, max_messages=6):
        # для каждого чата храним deque с сообщениями в формате dict для openai
        self.store = {}
        self.max_messages = max_messages

    def add_user_message(self, chat_id, text):
        self._ensure_chat(chat_id)
        self.store[chat_id].append({"role": "user", "content": text})

    def add_bot_message(self, chat_id, text):
        self._ensure_chat(chat_id)
        self.store[chat_id].append({"role": "assistant", "content": text})

    def get_formatted_history(self, chat_id):
        self._ensure_chat(chat_id)
        # возвращаем список сообщений (copy)
        return list(self.store[chat_id])

    def _ensure_chat(self, chat_id):
        if chat_id not in self.store:
            self.store[chat_id] = deque(maxlen=self.max_messages)

