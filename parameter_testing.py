import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY")
)

PROMPT = "Explain Artificial Intelligence in simple terms."

# Different experiments
experiments = [
    {
        "name": "Low Temperature",
        "temperature": 0.2,
        "max_tokens": 100,
        "system": "You are a helpful teacher."
    },
    {
        "name": "Medium Temperature",
        "temperature": 0.7,
        "max_tokens": 100,
        "system": "You are a helpful teacher."
    },
    {
        "name": "High Temperature",
        "temperature": 1.2,
        "max_tokens": 100,
        "system": "You are a helpful teacher."
    },
    {
        "name": "Short Response",
        "temperature": 0.7,
        "max_tokens": 50,
        "system": "You are a helpful teacher."
    },
    {
        "name": "Long Response",
        "temperature": 0.7,
        "max_tokens": 300,
        "system": "You are a helpful teacher."
    },
    {
        "name": "Coding Assistant",
        "temperature": 0.2,
        "max_tokens": 150,
        "system": "You are an expert Python developer."
    }
]

for experiment in experiments:

    print("\n" + "=" * 60)
    print(f"TEST: {experiment['name']}")
    print("=" * 60)

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=experiment["temperature"],
            max_tokens=experiment["max_tokens"],
            messages=[
                {
                    "role": "system",
                    "content": experiment["system"]
                },
                {
                    "role": "user",
                    "content": PROMPT
                }
            ]
        )

        print(response.choices[0].message.content)

    except Exception as e:
        print(f"Error: {e}")