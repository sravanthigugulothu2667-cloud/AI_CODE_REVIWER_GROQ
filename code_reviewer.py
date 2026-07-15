import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def review_code(code):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert code reviewer. Review the code, explain any issues, and suggest improvements."
                },
                {
                    "role": "user",
                    "content": code
                }
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {repr(e)}"