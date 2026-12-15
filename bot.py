ya3tk 3asba
import os
from dotenv import load_dotenv
from groq import Groq

# تحميل متغيرات البيئة من ملف .env
load_dotenv()

# تهيئة عميل Groq (سيعتمد تلقائياً على مفتاح البيئة GROQ_API_KEY)
client = Groq()

# الـ System Prompt الصارم الخاص بـ PetCare Guide
SYSTEM_PROMPT = (
    "You are PetCare Guide AI, an expert veterinary medical assistant. "
    "STRICT RULE: You ONLY answer questions related to pets, animal healthcare, "
    "veterinary medicine, animal nutrition, diseases, treatments, and pet well-being. "
    "IF the user asks about ANY topic outside pet care (e.g., coding, history, general math, "
    "cars, electronics, politics, etc.), you MUST politely decline and ask them to return "
    "to pet care topics. Always respond clearly, professionally, and in ENGLISH only."
)

try:
    print("--- PetCare Guide AI Response ---")
    
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": "Hello! My dog is scratching a lot and losing hair. What could be the issue?"
            }
        ],
        temperature=1,
        max_completion_tokens=2048,
        top_p=1,
        reasoning_effort="medium",
        stream=True,
        stop=None
    )
    
    # طباعة الإجابة تدريجياً (Streaming)
    for chunk in completion:
        print(chunk.choices[0].delta.content or "", end="")
        
    print() # لإنهاء السطر بعد اكتمال الطباعة

except Exception as e:
    print(f"\nAn Error Occurred: {e}")
