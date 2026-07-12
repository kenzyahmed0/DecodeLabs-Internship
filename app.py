from openai import OpenAI
from dotenv import load_dotenv
import os

# تحميل متغيرات البيئة
load_dotenv()

# قراءة الـ API Key
api_key = os.getenv("OPENROUTER_API_KEY")

print("API Key loaded:", api_key[:10] if api_key else None)

# إنشاء Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
    

)
print("🤖 AI Chatbot Started!")
print("Type 'exit' to quit.\n")

# حفظ المحادثة
history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # حفظ رسالة المستخدم
    history.append({
        "role": "user",
        "content": user_input
    })

    # إرسال المحادثة كاملة
    response = client.chat.completions.create(
    model="tencent/hy3:free",
    messages=history
)

    bot_reply = response.choices[0].message.content

    print("Bot:", bot_reply)

    # حفظ رد البوت
    history.append({
        "role": "assistant",
        "content": bot_reply
    })