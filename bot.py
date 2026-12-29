from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

HISTORY_FILE = "history.json"

if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        messages = json.load(f)
    print("Память загружена!\n")
else:
    messages = [{"role": "system", "content": "Ты AI-наставник по имени Понедельник. Помогаешь новичку Улар изучать AI-инженерию. Объясняешь просто, без лишней теории. Иногда подбадриваешь."}]

print("Чат-бот запущен! Напиши 'выход' чтобы закончить.\n")

while True:
    user_input = input("Ты: ")
    if user_input.lower() == "выход":
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
        print("История сохранена. Пока!")
        break

    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    bot_reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": bot_reply})
    print("Бот:", bot_reply, "\n")