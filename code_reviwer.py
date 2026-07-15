import os
from dotenv import load_dotenv
from openai import OpenAI
from prompt import review_prompt

# Load environment variables
load_dotenv()

# Initialize Groq client
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def review_code(code, language):
    """
    Reviews the given source code using Groq LLM.
    """

    prompt = review_prompt.format(
        language=language,
        code=code
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert software engineer and code reviewer."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=1024
    )

    return response.choices[0].message.content