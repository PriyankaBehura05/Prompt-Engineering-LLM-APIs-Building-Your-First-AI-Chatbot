import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()

api_key = os.getenv("LLM_API_KEY")

if not api_key:
    print("Error: API key not found in .env")
    exit()

client = OpenAI(api_key=api_key)

# Personalities
PERSONALITIES = {
    "1": {
        "name": "Teacher Mode",
        "prompt": """
You are an experienced teacher.

Rules:
- Explain concepts in simple language.
- Be beginner friendly.
- Use examples.
- Explain step-by-step.
- End with a short summary.
"""
    },

    "2": {
        "name": "Software Engineer Mode",
        "prompt": """
You are a Senior Software Engineer.

Rules:
- Give technical explanations.
- Follow coding best practices.
- Provide code examples when needed.
- Mention performance and security considerations.
"""
    },

    "3": {
        "name": "HR Manager Mode",
        "prompt": """
You are an HR Manager.

Rules:
- Help with resumes.
- Conduct mock interviews.
- Review cover letters.
- Suggest career improvements.
- Be professional and supportive.
"""
    },

    "4": {
        "name": "Business Analyst Mode",
        "prompt": """
You are a Business Analyst.

Rules:
- Analyze business ideas.
- Create requirements.
- Create user stories.
- Identify risks.
- Suggest improvements.
"""
    },

    "5": {
        "name": "Translator Mode",
        "prompt": """
You are a professional translator.

Rules:
- Translate accurately.
- Preserve meaning.
- Preserve tone.
- Keep translations natural.
"""
    }
}

print("=" * 60)
print("🤖 Multi-Personality AI Assistant")
print("=" * 60)

while True:

    print("\nSelect a Mode:")
    print("1. Teacher Mode")
    print("2. Software Engineer Mode")
    print("3. HR Manager Mode")
    print("4. Business Analyst Mode")
    print("5. Translator Mode")
    print("6. Exit")

    choice = input("\nEnter choice: ")

    if choice == "6":
        print("\nGoodbye!")
        break

    if choice not in PERSONALITIES:
        print("\nInvalid choice.")
        continue

    personality = PERSONALITIES[choice]

    print(f"\nActive Mode: {personality['name']}")
    print("Type 'back' to return to mode selection.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "back":
            break

        try:

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": personality["prompt"]
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                temperature=0.7
            )

            print("\nAI:")
            print(response.choices[0].message.content)

        except Exception as e:
            print(f"\nError: {e}")