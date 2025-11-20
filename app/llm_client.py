# app/llm_client.py
import os
import openai
from dotenv import load_dotenv
import asyncio

# Загружаем переменные окружения
load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")
openai.base_url = "https://openrouter.ai/api/v1"

# Модель по умолчанию, можно менять через .env
MODEL = os.getenv("OPENAI_MODEL", "meta-llama/llama-3.1-8b-instruct")


async def ask_llm(messages):
    """
    messages: список сообщений [{"role": "user","content":"..."}, ...]
    Возвращаем строку — ответ модели.
    """
    try:
        # Синхронный вызов нового API OpenAI оборачиваем в asyncio.to_thread
        def sync_call():
            return openai.chat.completions.create(
                model=MODEL,
                messages=messages,
                max_tokens=512,
                temperature=0.7
            )

        resp = await asyncio.to_thread(sync_call)

        # В новых версиях API сообщение хранится так:
        return resp.choices[0].message.content.strip()

    except Exception as e:
        return f"Ошибка LLM: {e}"







# # app/llm_client.py
# import os
# import openai
# from dotenv import load_dotenv
# import asyncio
#
# load_dotenv()
# openai.api_key = os.getenv("OPENAI_API_KEY")
# openai.base_url = "https://openrouter.ai/api/v1"
#
# MODEL = os.getenv("OPENAI_MODEL", "meta-llama/llama-3.1-8b-instruct")
#
# async def ask_llm(messages):
#     """
#     messages: список сообщений [{"role": "user", "content": "..."}, ...]
#     Возвращаем строку — ответ модели.
#     """
#     try:
#         # Если openai >=1.0.0
#         resp = await openai.chat.completions.acreate(
#             model=MODEL,
#             messages=messages,
#             max_tokens=512,
#             temperature=0.7
#         )
#         return resp.choices[0].message.content.strip()
#     except AttributeError:
#         # fallback для старой версии openai (синхронной)
#         def sync_call():
#             return openai.ChatCompletion.create(
#                 model=MODEL,
#                 messages=messages,
#                 max_tokens=512,
#                 temperature=0.7
#             )
#         resp = await asyncio.to_thread(sync_call)
#         return resp.choices[0].message.content.strip()
#     except Exception as e:
#         return f"Ошибка LLM: {e}"
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# # # app/llm_client.py
# # import os
# # import openai
# # from dotenv import load_dotenv
# #
# # load_dotenv()
# # openai.api_key = os.getenv("OPENAI_API_KEY")
# # openai.base_url = "https://openrouter.ai/api/v1"
# #
# # MODEL = os.getenv("OPENAI_MODEL", "meta-llama/llama-3.1-8b-instruct")
# #
# # async def ask_llm(messages):
# #     """
# #     messages: список сообщений [{"role": "user", "content": "..."}, ...]
# #     Возвращаем строку — ответ модели.
# #     """
# #     try:
# #         resp = await openai.chat.completions.acreate(
# #             model=MODEL,
# #             messages=messages,
# #             max_tokens=512,
# #             temperature=0.7
# #         )
# #         return resp.choices[0].message.content.strip()
# #     except Exception as e:
# #         return f"Ошибка LLM: {e}"
#
#
#
#
#
# # import os
# # import openai
# #
# # openai.api_key = os.getenv("OPENAI_API_KEY")
# # openai.base_url = "https://openrouter.ai/api/v1"
# #
# # MODEL = os.getenv("OPENAI_MODEL")
# #
# # def ask_llm(messages):
# #     try:
# #         r = openai.ChatCompletion.create(
# #             model=MODEL,
# #             messages=messages,
# #         )
# #         return r.choices[0].message.content
# #     except Exception as e:
# #         return f"Ошибка LLM: {e}"
#
#
#
#
#
#
#
# # # app/llm_client.py
# # import os
# # import openai
# # from dotenv import load_dotenv
# #
# # load_dotenv()
# # openai.api_key = os.getenv("OPENAI_API_KEY")
# # MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
# #
# # def ask_llm(messages):
# #     """
# #     messages: список сообщений в формате [{"role":"user","content":"..."}, ...]
# #     Возвращаем строку — ответ модели.
# #     """
# #     # Пример с Chat Completions API
# #     try:
# #         resp = openai.ChatCompletion.create(
# #             model=MODEL,
# #             messages=messages,
# #             max_tokens=512,
# #             temperature=0.7
# #         )
# #         return resp.choices[0].message.content.strip()
# #     except Exception as e:
# #         return f"Ошибка LLM: {e}"
# #
