# app/handlers.py
from aiogram import types, Router
from aiogram.filters import Command
from app.llm_client import ask_llm
from app.context_store import ContextStore

# Хранилище истории сообщений (для каждого чата)
context_store = ContextStore(max_messages=6)

# Создаём роутер
router = Router()

# Хендлер на команды /start и /help
@router.message(Command(commands=["start", "help"]))
async def cmd_start(message: types.Message):
    await message.reply("Привет! Я бот, использующий LLM. Отправь мне сообщение.")

# Основной эхо-хендлер
@router.message()
async def echo(message: types.Message):
    chat_id = message.chat.id
    user_text = message.text

    # Добавляем вопрос пользователя в контекст
    context_store.add_user_message(chat_id, user_text)
    history = context_store.get_formatted_history(chat_id)

    # Запрос к LLM
    llm_response = await ask_llm(history)  # ожидаем асинхронно

    # Добавляем ответ бота в контекст
    context_store.add_bot_message(chat_id, llm_response)

    # Отправляем ответ пользователю
    await message.reply(llm_response)









# # app/handlers.py
# from aiogram import types, Router
# from app.llm_client import ask_llm
# from app.context_store import ContextStore
#
# context_store = ContextStore(max_messages=6)  # хранит короткую историю
# router = Router()  # создаём роутер для регистрации хендлеров
#
# @router.message(commands=["start", "help"])
# async def cmd_start(message: types.Message):
#     await message.reply("Привет! Я бот, использующий LLM. Отправь мне сообщение.")
#
# @router.message()
# async def echo(message: types.Message):
#     chat_id = message.chat.id
#     user_text = message.text
#
#     # Добавляем вопрос в контекст
#     context_store.add_user_message(chat_id, user_text)
#     history = context_store.get_formatted_history(chat_id)
#
#     # Запрос к LLM
#     llm_response = await ask_llm(history)  # обратите внимание на await
#
#     # Сохраняем ответ в истории
#     context_store.add_bot_message(chat_id, llm_response)
#
#     await message.reply(llm_response)
