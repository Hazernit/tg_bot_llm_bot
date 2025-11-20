from dotenv import load_dotenv
import os

load_dotenv()       # важно ! без этого .env не загрузится

TOKEN = os.getenv("TELEGRAM_TOKEN")
MODEL = os.getenv("OPENAI_MODEL")
KEY = os.getenv("OPENAI_API_KEY")

print("TOKEN =", TOKEN)
print("MODEL =", MODEL)
print("KEY =", KEY)



# from dotenv import load_dotenv
# import os
#
# load_dotenv()       # важно ! без этого .env не загрузится
#
# TOKEN = os.getenv("TOKEN")
# print(TOKEN)
