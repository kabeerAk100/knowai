import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

question = input("What do you want to ask? ")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
    {
        "role": "system",
        "content": "You are a helpful AI tutor. Explain technical topics in simple language and use examples when useful."
    },
    {
        "role": "user",
        "content": question
    }
]
)

print("\nAI:", response.choices[0].message.content)
