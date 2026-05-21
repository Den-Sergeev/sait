import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def generate_website(prompt: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Ты генератор сайтов. "
                    "Возвращай только чистый HTML код "
                    "без пояснений и markdown."
                )
            },
            {
                "role": "user",
                "content": f"Создай сайт: {prompt}"
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content